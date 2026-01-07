# Installing Required Dependencies

You need to install `poetry` and `pnpm` before running the setup script.

## ⚠️ Fix SSL Certificate Issues (macOS)

If you encounter SSL certificate verification errors when installing Poetry, run this first:

```bash
"/Applications/Python 3.13/Install Certificates.command"
```

This installs the necessary SSL certificates for Python on macOS.

## Install Poetry

Choose one of these methods:

**Option 1 (Recommended - Using pip, after fixing SSL):**
```bash
pip3 install poetry
```

**Option 2 (Official Installer - requires SSL fix first):**
```bash
curl -sSL https://install.python-poetry.org | python3 -
```

After installation, add Poetry to your PATH by adding this to your `~/.zshrc`:
```bash
export PATH="$HOME/.local/bin:$PATH"
```

Then reload your shell:
```bash
source ~/.zshrc
```

**Option 3 (Using Homebrew):**
```bash
brew install poetry
```

**Option 3 (Using Homebrew):**
```bash
brew install poetry
```

## Install pnpm

Choose one of these methods:

**Option 1 (Recommended - Using npm):**
```bash
npm install -g pnpm
```

**Option 2 (Using Homebrew):**
```bash
brew install pnpm
```

**Option 3 (Official Installer):**
```bash
curl -fsSL https://get.pnpm.io/install.sh | sh -
```

After installation, reload your shell:
```bash
source ~/.zshrc
```

## Verify Installation

After installing both, verify they're available:

```bash
poetry --version
pnpm --version
```

## Continue Setup

Once both are installed, run the setup script again:

```bash
./scripts/setup.sh
```

