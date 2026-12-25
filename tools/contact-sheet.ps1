# Tile MonsterForge preview PNGs into a labelled contact sheet for review.
# Usage: powershell -File tools/contact-sheet.ps1 -Pattern "MF_HEAD_0[0-2]*" -Out MonsterForge/Reports/sheet.png
param([string]$Pattern = "MF_*", [string]$Out = "MonsterForge/Reports/contact_sheet.png", [int]$Cols = 5, [int]$Cell = 300, [string]$IdList = "")
Add-Type -AssemblyName System.Drawing
$files = Get-ChildItem "MonsterForge/Previews" -Filter "*.png" | Where-Object { if ($IdList) { ($IdList -split ",") -contains $_.BaseName } else { $_.BaseName -like $Pattern } } | Sort-Object Name
if (-not $files) { Write-Error "No previews match $Pattern"; exit 1 }
$rows = [math]::Ceiling($files.Count / $Cols)
$bmp = New-Object System.Drawing.Bitmap ($Cols * $Cell), ($rows * $Cell)
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.Clear([System.Drawing.Color]::FromArgb(28, 29, 32))
$g.InterpolationMode = 'HighQualityBicubic'
$font = New-Object System.Drawing.Font 'Segoe UI', 11
$brush = [System.Drawing.Brushes]::White
for ($i = 0; $i -lt $files.Count; $i++) {
  $img = [System.Drawing.Image]::FromFile($files[$i].FullName)
  $x = ($i % $Cols) * $Cell; $y = [math]::Floor($i / $Cols) * $Cell
  $g.DrawImage($img, $x, $y, $Cell, $Cell)
  $g.DrawString($files[$i].BaseName, $font, $brush, $x + 6, $y + 4)
  $img.Dispose()
}
$bmp.Save((Join-Path (Get-Location) $Out), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $bmp.Dispose()
"Wrote $Out ($($files.Count) previews)"
