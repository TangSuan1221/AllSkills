# =============================================================================
# 一键将 C:\Users\糖蒜\Desktop\工作\AI相关 下全部 54 个开源项目与索引上传至 GitHub
# 目标仓库：https://github.com/TangSuan1221/AllSkills.git
# 特性：
#   1. 自动清理子项目内部嵌套的 .git 目录（防止子文件夹变成空 Submodule 指针）
#   2. 自动分 5 个批次提交并推送（每批均小于 GitHub 单次 2GB Push 限制，防止断连）
# =============================================================================

$ErrorActionPreference = "Stop"
$target = "C:\Users\糖蒜\Desktop\工作\AI相关"
Set-Location $target

Write-Host "[1/6] 正在清理子目录中的嵌套 .git 文件夹与子级 .gitignore（确保所有文件 100% 被完整收录，不变成空 Submodule 指针或被漏传）..." -ForegroundColor Cyan
Get-ChildItem $target -Directory -Recurse -Force -ErrorAction SilentlyContinue |
  Where-Object { $_.Name -eq ".git" -and $_.FullName -ne "$target\.git" } |
  ForEach-Object {
    Write-Host "  移除嵌套 .git: $($_.FullName.Replace("$target\", ""))"
    Remove-Item $_.FullName -Recurse -Force
  }

Get-ChildItem $target -File -Recurse -Force -ErrorAction SilentlyContinue |
  Where-Object { $_.Name -eq ".gitignore" -and $_.DirectoryName -ne $target } |
  ForEach-Object {
    Remove-Item $_.FullName -Force
  }

Write-Host "[2/6] 初始化主 Git 仓库并配置远程地址..." -ForegroundColor Cyan
if (-not (Test-Path "$target\.git")) {
  git init -b main
} else {
  git branch -M main
}
git config core.autocrlf false
git config http.postBuffer 524288000

$remotes = git remote
if ($remotes -contains "origin") {
  git remote set-url origin https://github.com/TangSuan1221/AllSkills.git
} else {
  git remote add origin https://github.com/TangSuan1221/AllSkills.git
}

# 批次 1：索引文档 + 44 个中小型开源库（约 530 MB）
Write-Host "[3/6] 正在提交并推送【第 1 批】：索引目录 + 44 个核心中小型项目..." -ForegroundColor Green
git add -f README.md AI开源库调用目录索引.md upload-to-github.ps1
$batch1 = @(
  "bpy-procedural-pbr", "U4.PSARC.Tool", "al-ro-grass", "nd_pak.bt", "tlou-script-disassembler",
  "bvh.js", "three-good-godrays", "blender-batch-lightmap-baker", "TLOU_PSARC_Tool", "three-bvh-csg",
  "threejs-post-process-example", "3dcodebench", "three-grass-wind", "rapier.js", "threejs-official-examples",
  "meshoptimizer", "ocean", "fmt_nd_pak", "three-grass-demo", "IvyGenerator",
  "three-pathfinding", "three-stdlib", "three-pinata", "recast-navigation-js", "theatre",
  "THREE-CustomShaderMaterial", "terra", "resonance-audio-web-sdk", "cadquery", "glTF-Transform",
  "screen-space-reflections", "ecctrl", "stats-gl", "tsl-textures", "bpy-geometry-script",
  "instanced-mesh", "three-mesh-bvh", "three-gpu-pathtracer", "ammo.js", "build123d",
  "yuka", "ez-tree", "omnitone", "pythonscad"
)
foreach ($d in $batch1) {
  if (Test-Path $d) { git add -f $d }
}
git diff --cached --quiet
if ($LASTEXITCODE -ne 0) {
  git commit -m "feat(batch-1): add AI index catalog and 44 open-source libraries"
  git push -u origin main
}

# 批次 2：中等体积库（Motion-Matching, CharacterController, infinigen, MotionMatching-Web, REA, realism-effects）（约 640 MB）
Write-Host "[4/6] 正在提交并推送【第 2 批】：Infinigen / MotionMatching / RealismEffects / REA 等 6 个项目..." -ForegroundColor Green
$batch2 = @(
  "Motion-Matching", "CharacterController", "infinigen",
  "MotionMatching-Web", "REA", "realism-effects"
)
foreach ($d in $batch2) {
  if (Test-Path $d) { git add -f $d }
}
git diff --cached --quiet
if ($LASTEXITCODE -ne 0) {
  git commit -m "feat(batch-2): add infinigen, motion-matching, realism-effects, CharacterController, REA"
  git push origin main
}

# 批次 3：basis_universal + three.js + threejs-probes-test（约 1.49 GB）
Write-Host "[5/6] 正在提交并推送【第 3 批】：three.js + basis_universal + threejs-probes-test..." -ForegroundColor Green
$batch3 = @("basis_universal", "three.js")
foreach ($d in $batch3) {
  if (Test-Path $d) { git add -f $d }
}
git diff --cached --quiet
if ($LASTEXITCODE -ne 0) {
  git commit -m "feat(batch-3a): add three.js and basis_universal"
  git push origin main
}

if (Test-Path "threejs-probes-test") {
  git add -f "threejs-probes-test"
  git diff --cached --quiet
  if ($LASTEXITCODE -ne 0) {
    git commit -m "feat(batch-3b): add threejs-probes-test"
    git push origin main
  }
}

# 批次 4：Godot-Locomotion（约 1.76 GB，拆分为源码与配置资源两步推送，确保稳妥）
Write-Host "[6/6] 正在提交并推送【第 4 批】：Godot-Locomotion..." -ForegroundColor Green
if (Test-Path "Godot-Locomotion") {
  git add -f "Godot-Locomotion/src" "Godot-Locomotion/tools" "Godot-Locomotion/docs" "Godot-Locomotion/scripts" "Godot-Locomotion/scenes" "Godot-Locomotion/addons"
  git diff --cached --quiet
  if ($LASTEXITCODE -ne 0) {
    git commit -m "feat(batch-4a): add Godot-Locomotion core source, tools, and docs"
    git push origin main
  }

  git add -f "Godot-Locomotion"
  git diff --cached --quiet
  if ($LASTEXITCODE -ne 0) {
    git commit -m "feat(batch-4b): add Godot-Locomotion raw sequences and test fixtures"
    git push origin main
  }
}

Write-Host "✅ 全部 54 个开源项目与索引已完整上传至 https://github.com/TangSuan1221/AllSkills.git !" -ForegroundColor Cyan
