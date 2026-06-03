[CmdletBinding()]
param(
    [Parameter()]
    [string]$Path = "docs/requirements"
)

$targetPath = Resolve-Path -Path $Path

Write-Host "Converting PDFs in $targetPath"
uv run python tools/pyscripts/pdf_to_md.py --input $targetPath --output-same-folder

$docxFiles = Get-ChildItem -Path $targetPath -Filter *.docx -File
if ($docxFiles.Count -gt 0) {
    Write-Host "Converting DOCX files in $targetPath"
    uv run python tools/pyscripts/docx_to_md.py --input $targetPath --output-same-folder
}

$pptxFiles = Get-ChildItem -Path $targetPath -Filter *.pptx -File
if ($pptxFiles.Count -gt 0) {
    Write-Host "Converting PPTX files in $targetPath"
    foreach ($pptxFile in $pptxFiles) {
        uv run python tools/pyscripts/pptx_to_md.py --input $pptxFile.FullName --output ($pptxFile.DirectoryName | Join-Path -ChildPath ($pptxFile.BaseName + '.md'))
    }
}