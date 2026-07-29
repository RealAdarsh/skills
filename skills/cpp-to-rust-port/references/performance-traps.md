# Performance Traps in Ported Rust Code

Use this reference to avoid Rust patterns that silently degrade performance compared to the C++ original. These are the traps that pass correctness tests but fail benchmarks.

## Trap 1: Excessive Cloning

New Rust developers may call `.clone()` or `.to_owned()` to satisfy the borrow checker. Cloning owned collections such as `Vec`, `String`, and `HashMap` usually allocates and copies their contents; cloning handles such as `Arc` has different costs. Measure hot paths rather than banning clones categorically.

### Detection

```bash
# Locate clone calls for review
rg -n '\.clone\(\)' src/
```

Review every `.clone()` call. Ask: is this clone structurally necessary or am I avoiding a borrow redesign?

### Fixes

| Instead of | Use | When |
|---|---|---|
| `fn process(s: String)` | `fn process(s: &str)` | Function only reads the data |
| `data.clone()` passed to branch | `Cow<'a, T>` | Ownership needed only on some paths |
| `vec.clone()` for iteration | `&vec` or `vec.iter()` | Iteration does not need ownership |
| `map.get(key).cloned()` | `map.get(key)` and borrow | When the value is used briefly |
| Cloning into closures | `&` references or `Arc` for shared read access | Closures that outlive the borrow scope |

### Guideline

Use `&str` instead of `&String`, `&[T]` instead of `&Vec<T>`, and `&Path` instead of `&PathBuf` at API boundaries. Accept borrowed forms; let callers decide on ownership.

## Trap 2: Comparing Mismatched Build Profiles

Optimized Rust iterator pipelines often compile to code comparable to hand-written loops. Unoptimized builds intentionally preserve debug behavior and may perform very differently from optimized C++ builds.

### Impact

Benchmark comparisons run in debug mode are misleading. Always benchmark in release mode.

### Fix

For development builds where performance matters (integration tests, large data processing):

```toml
# Cargo.toml
[profile.dev]
opt-level = 1  # Basic optimization, keeps debug info

[profile.dev.package."*"]
opt-level = 2  # Optimize dependencies fully even in dev
```

## Trap 3: Enum Size Bloat

Rust enums carry a discriminant tag. All variants occupy the size of the largest variant.

```rust
// This enum is 24 bytes because of LargeVariant
enum Message {
    Ping,                           // 0 bytes payload
    Text(String),                   // 24 bytes payload
    LargeVariant([u8; 1024]),       // 1024 bytes payload  <-- inflates ALL variants
}
// sizeof Message = 1024 + discriminant
```

### Niche Optimization

The compiler uses invalid bit patterns to eliminate discriminants:

| Type | Size | Why |
|---|---|---|
| `Option<&T>` | 8 bytes | Null pointer used as `None` discriminant |
| `Option<NonZeroUsize>` | 8 bytes | Zero used as `None` discriminant |
| `Option<bool>` | 1 byte | Uses unused bit patterns |
| `Option<usize>` | 16 bytes | No niche available — discriminant added |

### Fix

Box large variants to keep the enum small:

```rust
enum Message {
    Ping,
    Text(String),
    LargeVariant(Box<[u8; 1024]>),  // Now 8 bytes (pointer)
}
// sizeof Message = 24 + discriminant
```

## Trap 4: Bounds Checking in Hot Loops

Rust checks indexed slice access unless the optimizer can prove the index is in bounds. The cost depends on the loop shape, compiler, target, and surrounding code.

### Fixes (in order of preference)

1. **Use iterators** — they often make bounds-check elimination easier and express the traversal directly:

```rust
// BAD: bounds check on every access
for i in 0..data.len() {
    sum += data[i];
}

// PREFERRED: direct traversal
for val in &data {
    sum += val;
}

// PREFERRED: iterator pipeline
let sum: u64 = data.iter().sum();
```

2. **Use `get_unchecked()` in verified unsafe blocks** (last resort):

```rust
// SAFETY: loop bound ensures i < data.len()
unsafe { sum += *data.get_unchecked(i); }
```

3. **Assert the bound once, then use a subslice**:

```rust
assert!(end <= data.len());
let window = &data[start..end];  // bounds checked once
for val in window {               // no further checks
    sum += val;
}
```

## Trap 5: Excessive FFI Boundary Crossings

FFI overhead varies by ABI, bridge library, marshaling, allocation, and payload size. Small calls made at high frequency are more likely to expose boundary overhead than coarse-grained calls over bulk data. Do not reuse benchmark ratios from another codebase.

### Fix

1. **Batch FFI calls.** Pass a slice of 1000 items instead of making 1000 individual calls.
2. **Move data in bulk.** Transfer ownership of large buffers across the boundary instead of copying elements.
3. **Minimize boundary crossings.** Do as much work as possible on one side before crossing.
4. **Profile the boundary.** Use `perf`/`instruments` to identify if FFI overhead is actually the bottleneck before optimizing.

## Trap 6: Allocation Pattern Differences

### Vec Growth Strategy

Rust and C++ collection growth strategies are implementation details and may differ by library version, platform, element type, or requested capacity.

### Fix

Pre-allocate when the size is known:

```rust
let mut buf = Vec::with_capacity(expected_size);
```

### Global Allocator

Rust uses the system allocator by default. If the C++ code relied on jemalloc or tcmalloc, switch explicitly:

```rust
// Cargo.toml
[dependencies]
tikv-jemallocator = "0.6"

// main.rs or lib.rs
#[global_allocator]
static GLOBAL: tikv_jemalloc::Jemalloc = tikv_jemalloc::Jemalloc;
```

### Box vs Stack

`Box<T>` represents heap ownership. Do not introduce it merely to imitate a C++ pointer; use it when stable indirection, recursive layout, trait objects, or reduced enum size justifies an allocation. Profile allocation frequency against the baseline.

## Trap 7: String Handling

C++ `std::string` is not necessarily UTF-8. Rust `String` is always valid UTF-8, and conversions from raw bytes (`&[u8]` to `&str`) require validation.

### Impact

UTF-8 validation on every conversion from C++ strings is an O(n) cost that did not exist in the C++ version.

### Fix

1. Use `String::from_utf8_unchecked` only behind a reviewed safe abstraction whose boundary contract proves UTF-8 validity.
2. Use `&[u8]` / `Vec<u8>` for binary data that is not text.
3. Use `OsStr`/`OsString` for filesystem paths and platform strings.
4. Avoid repeated validation — validate once at the FFI boundary, then use `&str` internally.

## Performance Verification Checklist

1. Always benchmark in `--release` mode. Never compare debug Rust vs optimized C++.
2. Use a benchmark harness such as Criterion and report its sampling and statistical configuration.
3. Profile allocations with DHAT (`--features dhat-heap`) or `jemalloc` stats.
4. Profile CPU with `perf record` (Linux) or Instruments (macOS).
5. Compare peak RSS (resident set size) between C++ and Rust versions.
6. Check for unexpected allocations with `#[global_allocator]` counting wrappers.
