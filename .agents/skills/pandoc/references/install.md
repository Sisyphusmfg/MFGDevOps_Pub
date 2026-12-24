# Install pandoc

Official install page: https://pandoc.org/installing.html  
Releases: https://github.com/jgm/pandoc/releases

Pandoc is **not** vendored in this git repo. Install once per machine.

## Windows

Use **one** method. Mixing winget, Chocolatey, and the MSI can leave two copies on PATH.

**winget (preferred):**

```powershell
winget install --source winget --exact --id JohnMacFarlane.Pandoc
```

**Chocolatey:**

```powershell
choco install pandoc
```

**MSI:** download the Windows installer from the Pandoc download page, run it, allow PATH update.

Then:

1. Close and reopen Cursor (and any terminal that was open)
2. `pandoc -v`
3. `python3 .cursor/scripts/document_chunk.py doctor`

LaTeX / MiKTeX is **not** required for markdown output.

## macOS

```bash
brew install pandoc
```

Or use the official macOS installer from the download page.

## Linux

Prefer the official amd64 `.deb` or tarball from the download page for a current release. Distro `apt install pandoc` may be older.

```bash
sudo dpkg -i pandoc-*.deb
pandoc -v
```

## Verify from this repo

```bash
python3 .cursor/scripts/document_chunk.py doctor
```

Expect `"pandoc": { "available": true, ... }`.
