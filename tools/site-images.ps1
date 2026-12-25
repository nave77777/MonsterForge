# Copies the part pictures used by the download page into site/img as 450 px JPEGs.
Add-Type -AssemblyName System.Drawing
$codec = [Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object MimeType -eq 'image/jpeg'
$q = New-Object Drawing.Imaging.EncoderParameters 1
$q.Param[0] = New-Object Drawing.Imaging.EncoderParameter ([Drawing.Imaging.Encoder]::Quality, [long]86)
$ids = [regex]::Matches([IO.File]::ReadAllText((Resolve-Path site/site.js)), "'(mf_\w+)'") | ForEach-Object { $_.Groups[1].Value }
foreach ($id in $ids) {
  $file = Get-ChildItem "storage/assets/*/$id/preview.*" | Select-Object -First 1
  $src = [Drawing.Image]::FromFile($file.FullName)
  $bmp = New-Object Drawing.Bitmap 450, 450, ([Drawing.Imaging.PixelFormat]::Format24bppRgb)
  $g = [Drawing.Graphics]::FromImage($bmp)
  $g.InterpolationMode = 'HighQualityBicubic'
  $g.DrawImage($src, 0, 0, 450, 450)
  $g.Dispose(); $src.Dispose()
  $bmp.Save((Join-Path (Resolve-Path site/img) "$id.jpg"), $codec, $q)
  $bmp.Dispose()
}
"$(@($ids).Count) pictures"
