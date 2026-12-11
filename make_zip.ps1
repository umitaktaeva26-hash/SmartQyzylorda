$ErrorActionPreference = "Stop"
$root = (Get-Location).Path
$destination = Join-Path $root "SmartQyzylorda.zip"
$excluded = '(^|\\)(\.git|\.venv|venv|__pycache__|staticfiles)(\\|$)|(^|\\)(db\.sqlite3|\.env|[^\\]+\.zip)$'
$files = Get-ChildItem -LiteralPath $root -Force -Recurse -File |
    Where-Object { $_.FullName.Substring($root.Length) -notmatch $excluded }

Add-Type -AssemblyName System.IO.Compression
$fileStream = [System.IO.File]::Open($destination, [System.IO.FileMode]::Create)
$archive = [System.IO.Compression.ZipArchive]::new(
    $fileStream,
    [System.IO.Compression.ZipArchiveMode]::Create
)
try {
    foreach ($file in $files) {
        $entryName = $file.FullName.Substring($root.Length).TrimStart('\').Replace('\', '/')
        $entry = $archive.CreateEntry($entryName, [System.IO.Compression.CompressionLevel]::Optimal)
        $inputStream = [System.IO.File]::OpenRead($file.FullName)
        $outputStream = $entry.Open()
        try {
            $inputStream.CopyTo($outputStream)
        }
        finally {
            $outputStream.Dispose()
            $inputStream.Dispose()
        }
    }
}
finally {
    $archive.Dispose()
    $fileStream.Dispose()
}

$size = (Get-Item -LiteralPath $destination).Length
if ($size -gt 10MB) {
    throw "ZIP exceeds 10 MB: $size bytes"
}
Write-Output "Created $destination ($size bytes)"
