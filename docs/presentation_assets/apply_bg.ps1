param([string]$Deck, [string]$Tpl, [string]$Out)
$ErrorActionPreference = 'Stop'
Copy-Item $Deck $Out -Force
$tplCopy = [IO.Path]::ChangeExtension($Out, '.tpl.pptx')
Copy-Item $Tpl $tplCopy -Force
$app = New-Object -ComObject PowerPoint.Application
$T = $app.Presentations.Open($tplCopy, $true, $false, $false)
$D = $app.Presentations.Open($Out, $false, $false, $false)
$k3 = [single](960.0 / $T.PageSetup.SlideWidth)   # template 1440pt -> 960pt
$cream = 0xDBEFFA      # FAEFDB as BGR
$titleColor = 0x524129 # 294152 as BGR

function Set-Bg($s) { $s.FollowMasterBackground = 0; $s.Background.Fill.Solid(); $s.Background.Fill.ForeColor.RGB = $cream }

function Paste-Scaled($srcShape, $dstSlide) {
    $p = $null
    for ($try = 0; $try -lt 6 -and -not $p; $try++) {
        $srcShape.Copy(); Start-Sleep -Milliseconds (250 + 250 * $try)
        try { $cand = $dstSlide.Shapes.Paste().Item(1) } catch { continue }
        if ($cand.Name -eq $srcShape.Name -and $cand.Type -eq $srcShape.Type) { $p = $cand } else { $cand.Delete() }
    }
    if (-not $p) { throw "paste failed for $($srcShape.Name)" }
    $p.LockAspectRatio = 0
    # size first, then position (rotated shapes shift when resized)
    $p.Width = [single]($srcShape.Width * $k3); $p.Height = [single]($srcShape.Height * $k3)
    $p.Left = [single]($srcShape.Left * $k3); $p.Top = [single]($srcShape.Top * $k3)
    if ($srcShape.HasTextFrame -and $srcShape.TextFrame.HasText) {
        $sr = $srcShape.TextFrame.TextRange; $dr = $p.TextFrame.TextRange
        for ($i = 1; $i -le $sr.Runs().Count -and $i -le $dr.Runs().Count; $i++) {
            $dr.Runs($i).Font.Size = [single]([Math]::Round($sr.Runs($i).Font.Size * $k3 * 2) / 2)
        }
        for ($i = 1; $i -le $sr.Paragraphs().Count -and $i -le $dr.Paragraphs().Count; $i++) {
            $sp = $sr.Paragraphs($i).ParagraphFormat; $dp = $dr.Paragraphs($i).ParagraphFormat
            if ($sp.LineRuleWithin -eq 0) { $dp.SpaceWithin = [single]($sp.SpaceWithin * $k3) }
        }
        $p.Width = [single]($srcShape.Width * $k3); $p.Height = [single]($srcShape.Height * $k3)
        $p.Left = [single]($srcShape.Left * $k3); $p.Top = [single]($srcShape.Top * $k3)
    }
    return $p
}

function Replace-WithTemplate($dstSlide, $srcSlide) {
    for ($i = $dstSlide.Shapes.Count; $i -ge 1; $i--) { $dstSlide.Shapes.Item($i).Delete() }
    $list = @(); foreach ($sh in $srcSlide.Shapes) { $list += $sh }
    foreach ($sh in $list) { [void](Paste-Scaled $sh $dstSlide) }
    Set-Bg $dstSlide
}

Replace-WithTemplate $D.Slides.Item(1) $T.Slides.Item(1)
Replace-WithTemplate $D.Slides.Item(16) $T.Slides.Item(13)
foreach ($sh in $D.Slides.Item(16).Shapes) {
    if ($sh.HasTextFrame -and $sh.TextFrame.HasText) {
        $size = $sh.TextFrame.TextRange.Font.Size
        $sh.TextFrame.TextRange.Text = "EM XIN CHÂN THÀNH CẢM ƠN QUÝ THẦY CÔ ĐÃ LẮNG NGHE!`rEm xin tiếp thu ý kiến và trả lời câu hỏi."
        $sh.TextFrame.TextRange.Paragraphs(2).Font.Size = [single]([Math]::Round($size * 0.6))
    }
}

$src = $T.Slides.Item(3)
for ($k = 2; $k -le 15; $k++) {
    $s = $D.Slides.Item($k)
    Set-Bg $s
    for ($i = $s.Shapes.Count; $i -ge 1; $i--) {
        $sh = $s.Shapes.Item($i)
        if ($sh.Type -eq 13 -and $sh.Left -lt 60 -and $sh.Top -lt 40 -and $sh.Width -lt 80) { $sh.Delete() }
    }
    $title = $null
    foreach ($sh in $s.Shapes) { if ($sh.Name -eq 'Title') { $title = $sh } }
    $b1 = Paste-Scaled $src.Shapes.Item('Freeform 2') $s
    $b2 = Paste-Scaled $src.Shapes.Item('Freeform 6') $s
    $pill = Paste-Scaled $src.Shapes.Item('Group 3') $s
    $pill.ZOrder(1); $b2.ZOrder(1); $b1.ZOrder(1)
    if ($title) {
        $title.Left = [single]($pill.Left + 20); $title.Width = [single]($pill.Width - 40)
        $title.Top = [single]($pill.Top + ($pill.Height - $title.Height) / 2 - 4)
        $tr = $title.TextFrame.TextRange
        $tr.ParagraphFormat.Alignment = 2
        $tr.Font.Color.RGB = $titleColor
        $title.TextFrame.VerticalAnchor = 3
        if ($tr.Text.Length -gt 40) { $tr.Font.Size = 24 }
    }
}
$D.Save(); $D.Close(); $T.Close()
Remove-Item $tplCopy
"done"
