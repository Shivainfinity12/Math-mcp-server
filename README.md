# Math MCP Server

[![M8ven Score](https://m8ven.ai/badge/mcp/shivainfinity12-math-mcp-server-9sp329?v=bc5e8b8aa0f2d898bc8d5ce764010472)](https://m8ven.ai/mcp/shivainfinity12-math-mcp-server-9sp329?s=readme)
![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
![FastMCP](https://img.shields.io/badge/FastMCP-4.2.6-555)
![MCP](https://img.shields.io/badge/Protocol-MCP-111111)
![uv](https://img.shields.io/badge/Package%20Manager-uv-6C47FF)
![Version](https://img.shields.io/badge/Version-0.1.0-blue)

A lightweight arithmetic server built with **FastMCP** and the **Model Context Protocol (MCP)**, enabling AI agents and MCP-compatible applications to delegate mathematical calculations to Python functions.

## Why Math MCP Server?

Language models can make arithmetic mistakes when generating answers directly. This project provides a standardized tool interface for performing basic calculations programmatically, without requiring a separate LLM API key, database, or external calculation service.

## Features

- Seven arithmetic tools exposed through MCP.
- Asynchronous Python tool handlers.
- Typed inputs and numeric results for ordinary real-valued calculations.
- Numeric conversion helper and explicit checks for invalid operations.
- Local stdio integration with compatible MCP clients.
- Reproducible dependency management with uv.

## Architecture

```mermaid
flowchart TD
    A[AI application / MCP host] <--> B[MCP client]
    B <-->|MCP over stdio| C[FastMCP server: arith]
    C --> D[Tool discovery and invocation]
    D --> E[Arithmetic tool handlers]
    E --> F[Numeric conversion and operation checks]
    F --> G[Python arithmetic]
    G --> H[Result or error]
    H --> C
```

The server registers tools with the `@mcp.tool()` decorator. A connected client discovers available tools, submits arguments, and receives the result or an error. The host application decides when to invoke tools and how to present their output.

## Available tools

| Tool | Arguments | Operation | Example result |
| --- | --- | --- | --- |
| `add` | `a: float, b: float` | a + b | add(10, 5) → 15.0 |
| `subtract` | `a: float, b: float` | a - b | subtract(10, 5) → 5.0 |
| `multiply` | `a: float, b: float` | a × b | multiply(10, 5) → 50.0 |
| `divide` | `a: float, b: float` | a / b | divide(10, 5) → 2.0 |
| `power` | `a: float, b: float` | a raised to b | power(2, 3) → 8.0 |
| `square_root` | `a: float` | Square root of a | square_root(64) → 8.0 |
| `modulus` | `a: float, b: float` | Python remainder | modulus(10, 3) → 1.0 |

## Getting started

### Prerequisites

- Python 3.12 or newer (the repository pins Python 3.12).
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- Git
- An MCP-compatible client to invoke the tools.

### Installation

```bash
git clone https://github.com/Shivainfinity12/Math-mcp-server.git
cd Math-mcp-server
uv sync --locked
```

### Run the server

```bash
uv run main.py
```

The entry point calls `mcp.run()`, using FastMCP's default stdio transport. The process waits for MCP messages; it is not a standalone interactive calculator or an HTTP endpoint.

## Connect an MCP client

For clients that accept a local `mcpServers` JSON configuration (such as Claude Desktop), add an entry like the following:

```json
{
  "mcpServers": {
    "math": {
      "command": "uv",
      "args": [
        "--directory",
        "D:/Projects/Math-mcp-server",
        "run",
        "main.py"
      ]
    }
  }
}
```

Replace the example directory with the absolute path to your clone. If your client cannot locate uv, use its absolute executable path. Save the configuration and restart or reload the client. Configuration locations and supported transports vary by client.

### Example prompts

Once the server is connected, try asking your AI assistant:

- What is 125 multiplied by 48?
- Calculate the square root of 144.
- Raise 2 to the power of 10.
- What is the remainder when 97 is divided by 7?
- Add 25 and 35, then multiply the result by 4.

A compatible tool-enabled assistant can discover and invoke the corresponding tools.

## Error handling and limitations

| Condition | Behavior in the implementation |
| --- | --- |
| Division by zero | Raises ValueError: Cannot divide by zero |
| Modulus by zero | Raises ZeroDivisionError: Modulus by zero |
| Negative square root | Raises ValueError: Cannot compute square root of a negative number |
| Unsupported input to conversion helper | Raises TypeError |
| Invalid numeric string passed to helper | Python float conversion raises ValueError |

The internal `_as_number()` helper converts integers, floats and numeric strings to floats. MCP clients should send JSON numbers because the public tool signatures are typed as floats; schema validation may reject other inputs before the helper runs.

Calculations use floating-point arithmetic, so rounding and precision limitations apply. The power operation does not explicitly guard against overflow, complex results from negative bases with fractional exponents, or zero raised to a negative power. Non-finite values are not explicitly rejected by the helper. This is not an arbitrary-precision or symbolic mathematics engine.

## Project structure

```text
Math-mcp-server/
├── main.py           # Server, conversion helper and seven tools
├── pyproject.toml    # Project metadata and dependencies
├── uv.lock           # Locked dependency versions
├── .python-version   # Python 3.12
├── .gitignore        # Generated files and virtual environment
└── README.md         # Project documentation
```

## Technology stack

| Technology | Purpose |
| --- | --- |
| Python 3.12+ | Core implementation |
| FastMCP | MCP server and tool registration |
| Model Context Protocol | Tool discovery and invocation |
| uv | Environment and dependency management |

The project declares `fastmcp>=4.2.6`; the current lockfile resolves FastMCP 4.2.6.

## Manual verification

Connect the server to an MCP client and invoke each tool using the examples in the tool table. Also verify that division by zero, modulus by zero and negative square roots return errors. No automated test suite is currently included in the repository.

## Potential improvements

- Automated unit and MCP integration tests.
- Explicit finite-number and exponentiation validation.
- Additional mathematical tools such as logarithms and trigonometry.
- Optional authenticated remote transport for hosted deployments.
- Continuous integration.

These are proposed enhancements, not currently implemented features.

## Contributing

Open an issue to report a bug or suggest a new tool. Contributions can be proposed through a pull request.

## Author

**Shiva Infinity** — [GitHub](https://github.com/Shivainfinity12)

## License

No license file is currently included. Check with the repository owner before redistributing or reusing the code.

## Resources

- [Model Context Protocol](https://modelcontextprotocol.io/)
- [FastMCP documentation](https://gofastmcp.com/)
- [uv documentation](https://docs.astral.sh/uv/)
