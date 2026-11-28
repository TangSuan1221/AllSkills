# =============================================================================
# 按需一键拉取《最后生还者2》Three.js WebGPU 全部 53 个开源仓库到本地
# =============================================================================
$target = $PSScriptRoot
Set-Location $target

$repos = @(
  @{ url="https://github.com/amrshaheen61/TLOU_PSARC_Tool.git"; dir="TLOU_PSARC_Tool" },
  @{ url="https://github.com/Ekey/U4.PSARC.Tool.git"; dir="U4.PSARC.Tool" },
  @{ url="https://github.com/alphazolam/fmt_nd_pak.git"; dir="fmt_nd_pak" },
  @{ url="https://github.com/alphazolam/nd_pak.bt.git"; dir="nd_pak.bt" },
  @{ url="https://gist.github.com/3a2da3cdbef11f4031f19b2a6feaeb5c.git"; dir="tlou-script-disassembler" },
  @{ url="https://github.com/techinz/blender-batch-lightmap-baker.git"; dir="blender-batch-lightmap-baker" },
  @{ url="https://github.com/gillesboisson/threejs-probes-test.git"; dir="threejs-probes-test" },
  @{ url="https://github.com/Experience-Monks/threejs-post-process-example.git"; dir="threejs-post-process-example" },
  @{ url="https://github.com/boytchev/tsl-textures.git"; dir="tsl-textures" },
  @{ url="https://github.com/FarazzShaikh/THREE-CustomShaderMaterial.git"; dir="THREE-CustomShaderMaterial" },
  @{ url="https://github.com/0beqz/realism-effects.git"; dir="realism-effects" },
  @{ url="https://github.com/0beqz/screen-space-reflections.git"; dir="screen-space-reflections" },
  @{ url="https://github.com/Ameobea/three-good-godrays.git"; dir="three-good-godrays" },
  @{ url="https://github.com/gkjohnson/three-gpu-pathtracer.git"; dir="three-gpu-pathtracer" },
  @{ url="https://github.com/pmndrs/three-stdlib.git"; dir="three-stdlib" },
  @{ url="https://github.com/agargaro/instanced-mesh.git"; dir="instanced-mesh" },
  @{ url="https://github.com/gkjohnson/three-mesh-bvh.git"; dir="three-mesh-bvh" },
  @{ url="https://github.com/agargaro/bvh.js.git"; dir="bvh.js" },
  @{ url="https://github.com/donmccurdy/glTF-Transform.git"; dir="glTF-Transform" },
  @{ url="https://github.com/zeux/meshoptimizer.git"; dir="meshoptimizer" },
  @{ url="https://github.com/BinomialLLC/basis_universal.git"; dir="basis_universal" },
  @{ url="https://github.com/dgreenheck/ez-tree.git"; dir="ez-tree" },
  @{ url="https://github.com/eliemichel/IvyGenerator.git"; dir="IvyGenerator" },
  @{ url="https://github.com/Nitash-Biswas/grass-shader-glsl.git"; dir="three-grass-demo" },
  @{ url="https://github.com/James-Smyth/three-grass-demo.git"; dir="three-grass-wind" },
  @{ url="https://github.com/Spacejack/terra.git"; dir="terra" },
  @{ url="https://github.com/jbouny/ocean.git"; dir="ocean" },
  @{ url="https://github.com/dgreenheck/three-pinata.git"; dir="three-pinata" },
  @{ url="https://github.com/gkjohnson/three-bvh-csg.git"; dir="three-bvh-csg" },
  @{ url="https://github.com/cc8887/Godot-Locomotion.git"; dir="Godot-Locomotion" },
  @{ url="https://github.com/dimforge/rapier.js.git"; dir="rapier.js" },
  @{ url="https://github.com/kripken/ammo.js.git"; dir="ammo.js" },
  @{ url="https://github.com/pmndrs/ecctrl.git"; dir="ecctrl" },
  @{ url="https://github.com/swift502/Sketchbook.git"; dir="CharacterController" },
  @{ url="https://github.com/JLPM22/MotionMatching.git"; dir="MotionMatching-Web" },
  @{ url="https://github.com/orangeduck/Motion-Matching.git"; dir="Motion-Matching" },
  @{ url="https://github.com/isaac-mason/recast-navigation-js.git"; dir="recast-navigation-js" },
  @{ url="https://github.com/donmccurdy/three-pathfinding.git"; dir="three-pathfinding" },
  @{ url="https://github.com/Mugen87/yuka.git"; dir="yuka" },
  @{ url="https://github.com/resonance-audio/resonance-audio-web-sdk.git"; dir="resonance-audio-web-sdk" },
  @{ url="https://github.com/GoogleChrome/omnitone.git"; dir="omnitone" },
  @{ url="https://github.com/RenaudRohlinger/stats-gl.git"; dir="stats-gl" },
  @{ url="https://github.com/theatre-js/theatre.git"; dir="theatre" },
  @{ url="https://github.com/princeton-vl/infinigen.git"; dir="infinigen" },
  @{ url="https://github.com/carson-katri/geometry-script.git"; dir="bpy-geometry-script" },
  @{ url="https://github.com/bsaleh1/Blender4.3-PBR.git"; dir="bpy-procedural-pbr" },
  @{ url="https://github.com/gaoypeng/3dcodebench.git"; dir="3dcodebench" },
  @{ url="https://github.com/CadQuery/cadquery.git"; dir="cadquery" },
  @{ url="https://github.com/gumyr/build123d.git"; dir="build123d" },
  @{ url="https://github.com/pythonscad/pythonscad.git"; dir="pythonscad" }
)

foreach ($r in $repos) {
  if (-not (Test-Path $r.dir)) {
    Write-Host "Cloning $($r.dir)..." -ForegroundColor Cyan
    git clone --depth 1 $r.url $r.dir
  } else {
    Write-Host "Already exists: $($r.dir)" -ForegroundColor DarkGray
  }
}
