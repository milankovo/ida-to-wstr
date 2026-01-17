# ida-to-wstr

Convert array variables to `wchar_t` arrays in IDA Pro's pseudocode view.

## Features

- Automatically converts array type declarations to `wchar_t` array types
- Useful for analyzing code that uses wide character strings
- Seamlessly integrates with the pseudocode decompiler view

## Usage

1. Open a binary in IDA Pro and navigate to the pseudocode view
2. Select an array variable in the pseudocode
3. Use the **Make wstr_t** action (typically bound to the 's' hotkey)
4. The variable type will be converted to a `wchar_t` array

## Compatibility

- IDA Pro 9.0 or later
- Windows (x86_64)
- Linux (x86_64)
- macOS (x86_64, ARM64)

## License

MIT
