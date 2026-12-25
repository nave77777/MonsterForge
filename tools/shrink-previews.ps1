# Replaces the 900 px PNG previews that ship with the app by 450 px JPEGs (about 10x smaller).
# Only touches a PNG whose full-size original is kept in MonsterForge/Previews.
Add-Type -AssemblyName System.Drawing
$codec = [Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object MimeType -eq 'image/jpeg'
$q = New-Object Drawing.Imaging.EncoderParameters 1
$q.Param[0] = New-Object Drawing.Imaging.EncoderParameter ([Drawing.Imaging.Encoder]::Quality, [long]86)
$done = 0; $kept = 0
foreach ($png in Get-ChildItem storage/assets -Recurse -Filter preview.png) {
  if (-not (Test-Path "MonsterForge/Previews/$($png.Directory.Name.ToUpper()).png")) { $kept++; continue }
  $src = [Drawing.Image]::FromFile($png.FullName)
  $bmp = New-Object Drawing.Bitmap 450, 450, ([Drawing.Imaging.PixelFormat]::Format24bppRgb)
  $g = [Drawing.Graphics]::FromImage($bmp)
  $g.InterpolationMode = 'HighQualityBicubic'
  $g.DrawImage($src, 0, 0, 450, 450)
  $g.Dispose(); $src.Dispose()
  $bmp.Save((Join-Path $png.DirectoryName 'preview.jpg'), $codec, $q)
  $bmp.Dispose()
  Remove-Item $png.FullName
  $done++
}
"shrunk $done, left as PNG $kept"
