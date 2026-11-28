# 《最后生还者2》Three.js WebGPU 场景开源项目总目录（AI 低 Token 精准调用指南）

> **GitHub 仓库**：[TangSuan1221/AllSkills](https://github.com/TangSuan1221/AllSkills)  
> **本地目录位置**：`C:\Users\糖蒜\Desktop\工作\AI相关\`  
> **核心目的**：供 AI Agent 在开发 Three.js WebGPU（`WebGPURenderer` + `three/tsl`）废墟场景、潮湿材质、植被生态、Traversal 交互与潜行 AI 时，**按需直读核心源码文件或按开源链接拉取，严禁盲目全盘扫描，最大化节省 Token**。

---

## 0. AI Agent 调用铁律（必读，防 Token 爆炸）

1. **严禁全盘遍历大体积仓库**：
   - `three.js`、`basis_universal`、`ammo.js`、`rapier.js`、`theatre`、`REA`、`Godot-Locomotion`、`infinigen` 体积巨大，**绝对禁止**对其根目录执行无过滤的 `Grep` 或 `Glob`。
2. **直奔「AI 必读入口文件」**：
   - 每个项目下方均已标出 **【开源项目地址】**、**【AI 必读核心路径】** 与 **【禁止读取黑洞区】**，请直接 `Read` 指定的核心 `.js` / `.ts` / `.py` / `.cs` 文件。
3. **优先使用 Three.js WebGPU 原生 TSL 节点**：
   - 凡是 `three.js/examples/jsm/tsl/display/` 下已内置的后处理节点（如 `GTAONode`、`SSRNode`、`SSGINode`、`GodraysNode`），**优先直接引用官方 TSL 版本**，旧版 WebGL 库（如 `realism-effects`、`screen-space-reflections`）仅作为算法与参数调优参考。

---

## 1. 场景需求 → 最优文件极速路由表（按任务查表）

### 场景 A：潮湿混凝土、雨水流痕、裂缝青苔、积水路面（旅馆中庭 / 淹水隧道）
- **多层材质程序化噪波（铁锈/水泥/砖块/水滴）** 👉 `tsl-textures/src/concrete.js`、`tsl-textures/src/rust.js`、`tsl-textures/src/water-drops.js`、`tsl-textures/src/bricks.js`（[boytchev/tsl-textures](https://github.com/boytchev/tsl-textures)）
- **水面网格与波纹反射（WebGPU 原生）** 👉 `three.js/examples/jsm/objects/WaterMesh.js`、`three.js/examples/jsm/objects/Water2Mesh.js`、`three.js/examples/jsm/objects/ReflectorForSSRPass.js`（[mrdoob/three.js](https://github.com/mrdoob/three.js)）
- **屏幕空间反射（SSR）与全局光照（SSGI）** 👉 `three.js/examples/jsm/tsl/display/SSRNode.js`、`three.js/examples/jsm/tsl/display/SSGINode.js`
- **三平面映射（Triplanar）与自定义 PBR 扩展参考** 👉 `THREE-CustomShaderMaterial/src/index.ts`（[FarazzShaikh/THREE-CustomShaderMaterial](https://github.com/FarazzShaikh/THREE-CustomShaderMaterial)）

### 场景 B：温室玻璃大棚、丁达尔体积光、潮湿雾气、室内光照烘焙与探针、冷暖胶片调色
- **WebGPU 原生体积光（Godrays）** 👉 `three.js/examples/jsm/tsl/display/GodraysNode.js`（外部参考：`three-good-godrays/src/godrays.frag` — [Ameobea/three-good-godrays](https://github.com/Ameobea/three-good-godrays)）
- **地面实况环境光遮蔽（压暗废墟角落）** 👉 `three.js/examples/jsm/tsl/display/GTAONode.js`（示例：`threejs-official-examples/demos/webgpu_postprocessing_ao.html`）
- **胶片颗粒、镜头脏迹、漂白绕过、3D LUT 调色** 👉 `three.js/examples/jsm/tsl/display/FilmNode.js`、`lensDirt.js`、`BleachBypass.js`、`Lut3DNode.js`；GLSL LUT 模块化工程参考：`threejs-post-process-example/demo.js`（[Experience-Monks/threejs-post-process-example](https://github.com/Experience-Monks/threejs-post-process-example)）
- **室内多区域光照探针体积（Irradiance / Reflection Probe Volumes）** 👉 `threejs-probes-test/libs/probes/src/volume/IrradianceProbeVolume.ts`、`threejs-probes-test/libs/probes/src/materials/extendProbesMaterial.ts`（[gillesboisson/threejs-probes-test](https://github.com/gillesboisson/threejs-probes-test)）
- **Blender 批量烘焙 Lightmap 导出至 Three.js 管线** 👉 `blender-batch-lightmap-baker/lightmap_baker.py`（[techinz/blender-batch-lightmap-baker](https://github.com/techinz/blender-batch-lightmap-baker)）、`threejs-official-examples/demos/webgpu_lightmap_baking.html`
- **官方精选示例库（Bloom / LUT / GTAO / ShadowMap CSM / glTF PBR / LightProbe）** 👉 `threejs-official-examples/demos/`、`threejs-official-examples/jsm/`
- **叶片次表面透射（蕨类背光翠绿感）** 👉 `three.js/examples/jsm/tsl/display/SSSNode.js` + `MeshPhysicalNodeMaterial.transmissionNode`

### 场景 C：倒塌大楼藤蔓攀爬、屋顶茂密蕨类、风场草地
- **参数化树木与灌木生成** 👉 `ez-tree/src/lib/tree.js`、`ez-tree/src/lib/presets/`（[dgreenheck/ez-tree](https://github.com/dgreenheck/ez-tree)）
- **沿建筑外墙攀爬生长的常春藤算法** 👉 `IvyGenerator/src/Ivy.cpp`（[eliemichel/IvyGenerator](https://github.com/eliemichel/IvyGenerator)，核心生长状态机仅 200 行，极易转写为 TS）
- **写实风场草地与叶片透光着色器** 👉 `al-ro-grass/projects/grass/grass.js`（[al-ro/al-ro.github.io](https://github.com/al-ro/al-ro.github.io)）、`three-grass-demo/src/shaders/`（[Nitash-Biswas/grass-shader-glsl](https://github.com/Nitash-Biswas/grass-shader-glsl)）、`three-grass-wind/index.html`（[James-Smyth/three-grass-demo](https://github.com/James-Smyth/three-grass-demo)）
- **废墟表面按权重自动散布植被** 👉 `three.js/examples/jsm/math/MeshSurfaceSampler.js`

### 场景 D：坍塌楼板缺口、破损墙洞、碎玻璃与高密度废墟流送
- **网格布尔挖洞（在白盒墙体/楼板上啃出破口）** 👉 `three-bvh-csg/src/core/Evaluator.js`、`three-bvh-csg/src/objects/Brush.js`（[gkjohnson/three-bvh-csg](https://github.com/gkjohnson/three-bvh-csg)）
- **Voronoi 泰森多边形实时/预计算网格破碎** 👉 `three-pinata/src/lib/Fragmenter.js`、`three-pinata/src/lib/Voronoi.js`（[dgreenheck/three-pinata](https://github.com/dgreenheck/three-pinata)）
- **数万废墟散件/同族门窗的 BVH 视锥裁剪与自动 LOD** 👉 `instanced-mesh/src/core/InstancedMesh2.ts`（[agargaro/instanced-mesh](https://github.com/agargaro/instanced-mesh)）
- **三角面级 BVH 射线加速（含 WebGPU Compute 支持）** 👉 `three-mesh-bvh/src/index.js`、`three-mesh-bvh/src/webgpu/`（[gkjohnson/three-mesh-bvh](https://github.com/gkjohnson/three-mesh-bvh)）

### 场景 E：角色翻越（Vault / Mantle）、攀爬（Climb）、步伐动画系统（ALS / Lyra）、绳索物理、潜行 AI 与空间音频
- **3A 级角色运动与攀爬算法核心（ALS V4 + UE5 Lyra 完整移植 + Web 38 骨动画导出）** 👉 `Godot-Locomotion/src/Als.Core/Locomotion/`、`Godot-Locomotion/src/Als.Core/Actions/`、`Godot-Locomotion/tools/web_export/export_web_animations.mjs`（[cc8887/Godot-Locomotion](https://github.com/cc8887/Godot-Locomotion)）
- **胶囊体控制器与 Rapier 物理触发器** 👉 `ecctrl/src/character/`（[pmndrs/ecctrl](https://github.com/pmndrs/ecctrl)）、`CharacterController/src/ts/characters/`（[swift502/Sketchbook](https://github.com/swift502/Sketchbook)）
- **动作匹配（Motion Matching 惯性化平滑过渡）** 👉 `MotionMatching-Web/src/`（[JLPM22/MotionMatching](https://github.com/JLPM22/MotionMatching)）、`Motion-Matching/resources/motion_matching.cpp`（[orangeduck/Motion-Matching](https://github.com/orangeduck/Motion-Matching)）
- **多层室内外 NavMesh 烘焙与翻越/爬梯链接（Off-Mesh Links）** 👉 `recast-navigation-js/packages/recast-navigation-three/src/`、`recast-navigation-js/packages/recast-navigation-core/src/`（[isaac-mason/recast-navigation-js](https://github.com/isaac-mason/recast-navigation-js)）
- **潜行敌人视线感知（Vision）与残影搜寻记忆（MemorySystem）** 👉 `yuka/src/perception/vision/Vision.js`、`yuka/src/perception/memory/MemorySystem.js`（[Mugen87/yuka](https://github.com/Mugen87/yuka)）
- **室内地下室混响与墙体遮挡闷音（空间音频）** 👉 `resonance-audio-web-sdk/src/resonance-audio.js`（[resonance-audio/resonance-audio-web-sdk](https://github.com/resonance-audio/resonance-audio-web-sdk)）

### 场景 F：用 Python 代码批量生成 3D 资产、室内外建筑构件、程序化旧化材质与精准尺寸 Prefab
- **场景/艺术级程序化资产与磨损材质生成（门窗/货架/家具/岩石/蕨类/旧化 Wear & Tear）** 👉 `infinigen/src/infinigen/assets/objects/`、`infinigen/src/infinigen/assets/materials/wear_tear/`（[princeton-vl/infinigen](https://github.com/princeton-vl/infinigen)）
- **纯 Python 编写 Blender Geometry Nodes（几何节点）与 Shader Nodes（材质节点）** 👉 `bpy-geometry-script/shader.py`、`bpy-geometry-script/api/`（[carson-katri/geometry-script](https://github.com/carson-katri/geometry-script)）、`bpy-procedural-pbr/Blender Texture Scripts/`（[bsaleh1/Blender4.3-PBR](https://github.com/bsaleh1/Blender4.3-PBR)）
- **AI 代码生成 3D 模型与材质的 Prompt 与评测脚本模板（3DCodeBench）** 👉 `3dcodebench/prompts/`、`3dcodebench/core/`、`3dcodebench/tasks/`（[gaoypeng/3dcodebench](https://github.com/gaoypeng/3dcodebench)）
- **工程级精确尺寸 B-rep 参数化建模（严格控制门洞 0.9×2.1m、窗框、工作台、保险箱、管道法兰）** 👉 `build123d/src/build123d/objects_part.py`（[gumyr/build123d](https://github.com/gumyr/build123d)）、`cadquery/cadquery/cq.py`（[CadQuery/cadquery](https://github.com/CadQuery/cadquery)）、`pythonscad/examples/Python/`（[pythonscad/pythonscad](https://github.com/pythonscad/pythonscad)）

---

## 2. 全量项目详细清单与开源地址（共 54 个项目）

### 一、TLOU2 原版资产逆向与关卡规范提取（6 个）

#### 1. `TLOU_PSARC_Tool`
- **开源地址**：https://github.com/amrshaheen61/TLOU_PSARC_Tool
- **作用**：解包与重打包《最后生还者》`.psarc` 归档文件，支持通过 `FilesMap.txt` 映射路径。
- **AI 必读核心路径**：`TLOU_PSARC_Tool/README.md`
- **禁止读取区**：二进制产物与大型测试包。

#### 2. `U4.PSARC.Tool`
- **开源地址**：https://github.com/Ekey/U4.PSARC.Tool
- **作用**：针对顽皮狗引擎（Uncharted 4 / TLOU2 同架构）的 C# 版 PSARC 归档结构解析与解包源码。
- **AI 必读核心路径**：`U4.PSARC.Tool/U4.PSARC.Tool/` 下的 `.cs` 结构定义文件。

#### 3. `fmt_nd_pak`
- **开源地址**：https://github.com/alphazolam/fmt_nd_pak
- **作用**：Noesis Python 插件，直接解析 TLOU Part I / Part II 的 `.pak` 几何体（LOD0–LOD3）、骨骼绑定（`*-base.pak`）与 DDS 贴图。
- **AI 必读核心路径**：`fmt_nd_pak/fmt_nd_pak.py`、`fmt_nd_pak/README.md`
- **调用提示**：要写自动化脚本统计原版 Prefab 尺寸直方图时，直接读取 `fmt_nd_pak.py` 中的 `GEOMETRY_1` 解析逻辑。

#### 4. `nd_pak.bt`
- **开源地址**：https://github.com/alphazolam/nd_pak.bt
- **作用**：010 Editor 二进制模板，完整声明了顽皮狗 `.pak` 内部结构（`Page[0-3] -> GEOMETRY_1 -> SubmeshDescs -> Material`）。
- **AI 必读核心路径**：`nd_pak.bt/nd_pak.bt`

#### 5. `tlou-script-disassembler`
- **开源地址**：https://gist.github.com/aerosoul94/3a2da3cdbef11f4031f19b2a6feaeb5c
- **作用**：顽皮狗引擎 DC 脚本虚拟机字节码（`.bin`）反汇编器，揭示交互物状态机、`StringId` CRC32 哈希与 `callFf` 原生函数调用。
- **AI 必读核心路径**：`tlou-script-disassembler/dc-disassemble.py`

#### 6. `REA`
- **开源地址**：本地逆向工程分析工具集工作台
- **作用**：本地逆向工程分析工具集与插件工作台。
- **AI 必读核心路径**：`REA/rea-main/README.md`、`REA/rea-main/AGENTS.md`
- **禁止读取区**：`REA/rea-main.zip`、`REA/rea-main/third_party`、`REA/rea-main/CHANGELOG.md`（500KB+，严禁读取）。

---

### 二、Three.js WebGPU 渲染管线、TSL 材质、光照探针、Lightmap 与后处理（12 个）

#### 7. `three.js`
- **开源地址**：https://github.com/mrdoob/three.js
- **作用**：Three.js 官方完整核心库与 WebGPU / TSL（Three.js Shading Language）源码。
- **AI 必读核心路径**：
  - TSL 后处理节点：`three.js/examples/jsm/tsl/display/`（含 `GTAONode.js`、`SSRNode.js`、`SSGINode.js`、`GodraysNode.js`、`SSSNode.js`、`Lut3DNode.js`、`FilmNode.js`、`BleachBypass.js`、`lensDirt.js`、`TRAANode.js`）
  - WebGPU 水面与反射对象：`three.js/examples/jsm/objects/WaterMesh.js`、`Water2Mesh.js`、`ReflectorForSSRPass.js`、`SkyMesh.js`
  - 表面散布与贴花：`three.js/examples/jsm/math/MeshSurfaceSampler.js`、`three.js/examples/jsm/geometries/DecalGeometry.js`
  - TSL 核心节点定义：`three.js/src/nodes/`
- **禁止读取区**：`three.js/examples/models/`、`three.js/examples/textures/`、`three.js/examples/fonts/`。

#### 8. `threejs-official-examples`
- **开源地址**：https://github.com/mrdoob/three.js/tree/dev/examples
- **作用**：从 Three.js 官方示例库中专门抽离出的**精选示例独立目录**（已过滤掉无关示例与庞大二进制资产），聚焦 **Post-processing（UnrealBloom / 3D LUT / SSAO / GTAO / SSGI / SSR）、ShadowMap（CSM 级联阴影 / VSM / Progressive）、glTF PBR 材质、Lightmap 烘焙与 LightProbe 光照探针**，是最稳妥的官方标准 API 写法参考。
- **AI 必读核心路径**：
  - WebGPU 官方示例（优先读）：`threejs-official-examples/demos/webgpu_postprocessing_ao.html`（GTAO）、`webgpu_postprocessing_3dlut.html`、`webgpu_postprocessing_bloom.html`、`webgpu_postprocessing_ssgi.html`、`webgpu_postprocessing_ssr_stochastic.html`、`webgpu_postprocessing_godrays.html`、`webgpu_shadowmap_csm.html`、`webgpu_lightmap_baking.html`、`webgpu_materials_lightmap.html`、`webgpu_lightprobes_sponza.html`、`webgpu_custom_fog_scattering.html`
  - WebGL 官方对照示例：`threejs-official-examples/demos/webgl_postprocessing_gtao.html`、`webgl_postprocessing_3dlut.html`、`webgl_lightprobes_sponza.html`
  - 核心 JSM 模块：`threejs-official-examples/jsm/tsl/display/`、`threejs-official-examples/jsm/postprocessing/`、`threejs-official-examples/jsm/lights/`、`threejs-official-examples/jsm/csm/`

#### 9. `blender-batch-lightmap-baker`
- **开源地址**：https://github.com/techinz/blender-batch-lightmap-baker
- **作用**：将 Blender 烘焙的 Lightmap 批量自动化导出并应用到 Three.js 场景的完整工作流脚本，省去手动烘焙和切图时间，大幅提升大型室内废墟关卡的运行帧率。
- **AI 必读核心路径**：`blender-batch-lightmap-baker/lightmap_baker.py`、`blender-batch-lightmap-baker/README.md`
- **禁止读取区**：`blender-batch-lightmap-baker/docs/assets/images/`。

#### 10. `threejs-probes-test`
- **开源地址**：https://github.com/gillesboisson/threejs-probes-test
- **作用**：Three.js 室内外光照探针体积（Probe Volumes）的完整工程实现，包含 **Irradiance Probe Volume（漫反射辐射度探针网格）**、**Reflection Probe Volume（局部反射探针体积）**、Lightmap 混合以及室内多区域（如隧道口→幽暗深处、走廊→房间）的平滑间接光过渡与可见性层管理。
- **AI 必读核心路径**：
  - 探针体积管理：`threejs-probes-test/libs/probes/src/volume/IrradianceProbeVolume.ts`、`ReflectionProbeVolume.ts`、`ProbeVolumeGroup.ts`
  - 材质注入与 Shader：`threejs-probes-test/libs/probes/src/materials/extendProbesMaterial.ts`、`threejs-probes-test/libs/probes/src/materials/shader/`
  - 烘焙数据加载与 Lightmap 绑定：`threejs-probes-test/libs/probes/src/handlers/ProbeVolumeHandler.ts`、`LightmapHandler.ts`、`threejs-probes-test/libs/probes/src/loader/BakeLoader.ts`
- **禁止读取区**：`threejs-probes-test/apps/sponza-demo/assets/`、`threejs-probes-test/doc/*.png`、`threejs-probes-test/infra/`。

#### 11. `threejs-post-process-example`
- **开源地址**：https://github.com/Experience-Monks/threejs-post-process-example
- **作用**：由 Experience-Monks 开源的模块化后处理管线与 GLSL LUT（色彩查找表）电影级调色工程示例，结构极简清晰，方便为写实废墟场景快速套用统一的冷峻胶片色彩风格。
- **AI 必读核心路径**：`threejs-post-process-example/demo.js`、`threejs-post-process-example/shaders/lut.frag`、`threejs-post-process-example/shaders/pass.vert`
- **禁止读取区**：`threejs-post-process-example/images/*.png`。

#### 12. `tsl-textures`
- **开源地址**：https://github.com/boytchev/tsl-textures
- **作用**：纯 WebGPU TSL 编写的程序化材质函数库，可直接作为节点混入 `MeshStandardNodeMaterial` 实现潮湿污渍、剥落混凝土、铁锈与水滴。
- **AI 必读核心路径**：
  - 核心入口与工具：`tsl-textures/src/tsl-textures.js`、`tsl-textures/src/tsl-utils.js`
  - 废墟高频材质：`tsl-textures/src/concrete.js`（混凝土）、`rust.js`（铁锈）、`bricks.js`（砖墙）、`water-drops.js`（水滴）、`waves.js`（波纹）、`caustics.js`（焦散）、`perlin-noise.js`（柏林噪波）、`voronoi-cells.js`（裂纹细胞）、`turbulent-smoke.js`（烟雾）、`wood.js`（木材）、`roman-paving.js`（铺路石）、`rough-clay.js`（泥土）。
- **禁止读取区**：`tsl-textures/assets/`、`tsl-textures/docs/`。

#### 13. `THREE-CustomShaderMaterial`
- **开源地址**：https://github.com/FarazzShaikh/THREE-CustomShaderMaterial
- **作用**：在不重写整个 PBR 光照模型的前提下扩展 Three.js 标准材质，适合参考其顶点位移、三平面映射（Triplanar）与高度混合注入方式。
- **AI 必读核心路径**：`THREE-CustomShaderMaterial/src/index.ts`、`THREE-CustomShaderMaterial/src/patchMaps.ts`

#### 14. `realism-effects`
- **开源地址**：https://github.com/0beqz/realism-effects
- **作用**：包含高质量 SSGI（屏幕空间全局光照）、SVGF 降噪、GTAO、HBAO、TRAA 抗锯齿的完整 Shader 实现参考。
- **AI 必读核心路径**：`realism-effects/src/ssgi/`、`realism-effects/src/denoise/`、`realism-effects/src/gtao/`、`realism-effects/src/traa/`

#### 15. `screen-space-reflections`
- **开源地址**：https://github.com/0beqz/screen-space-reflections
- **作用**：屏幕空间反射（SSR）与时域累积解析（Temporal Resolve）实现，适合调优湿滑地面与积水倒影。
- **AI 必读核心路径**：`screen-space-reflections/src/SSREffect.js`、`screen-space-reflections/src/material/`、`screen-space-reflections/src/temporal-resolve/`

#### 16. `three-good-godrays`
- **开源地址**：https://github.com/Ameobea/three-good-godrays
- **作用**：基于阴影贴图步进（Shadowmap Raymarching）与双边滤波降噪的真三维丁达尔体积光。
- **AI 必读核心路径**：`three-good-godrays/src/godrays.frag`、`three-good-godrays/src/bilateralFilter.frag`、`three-good-godrays/src/index.ts`

#### 17. `three-gpu-pathtracer`
- **开源地址**：https://github.com/gkjohnson/three-gpu-pathtracer
- **作用**：基于 BVH 的 GPU 路径追踪器，可用于关卡编辑器离线烘焙高质量 Lightmap / 环境光遮蔽贴图。
- **AI 必读核心路径**：`three-gpu-pathtracer/src/core/`、`three-gpu-pathtracer/src/shaders/`

#### 18. `three-stdlib`
- **开源地址**：https://github.com/pmndrs/three-stdlib
- **作用**：Three.js 标准工具库，重点使用其中的 `SkeletonUtils`（骨骼克隆与动捕动画重定向）。
- **AI 必读核心路径**：`three-stdlib/src/utils/SkeletonUtils.ts`

---

### 三、大规模废墟场景流送、实例化、BVH 与资产压缩（6 个）

#### 19. `instanced-mesh`（`@three.ez/instanced-mesh`）
- **开源地址**：https://github.com/agargaro/instanced-mesh
- **作用**：增强型 `InstancedMesh2`，支持单实例独立可见性/矩阵更新、BVH 极速视锥裁剪（Frustum Culling）、自动多级 LOD（`addLOD`）与阴影优化。
- **AI 必读核心路径**：`instanced-mesh/src/core/InstancedMesh2.ts`、`instanced-mesh/src/core/feature/LOD.ts`、`instanced-mesh/src/core/feature/FrustumCulling.ts`

#### 20. `three-mesh-bvh`
- **开源地址**：https://github.com/gkjohnson/three-mesh-bvh
- **作用**：三角面级 BVH 空间加速结构，用于极速射线检测（交互拾取、AI 视线遮挡 LOS、相机防穿墙、贴花投射）及静态网格碰撞，已包含 WebGPU 支持。
- **AI 必读核心路径**：`three-mesh-bvh/src/index.js`、`three-mesh-bvh/src/core/MeshBVH.js`、`three-mesh-bvh/src/webgpu/`

#### 21. `bvh.js`
- **开源地址**：https://github.com/agargaro/bvh.js
- **作用**：轻量无依赖的动态增量式 BVH 库，适合管理大地图街区流送块（Chunk Streaming）与动态实体空间查询。
- **AI 必读核心路径**：`bvh.js/src/BVH.ts`、`bvh.js/src/BVHNode.ts`

#### 22. `glTF-Transform`
- **开源地址**：https://github.com/donmccurdy/glTF-Transform
- **作用**：离线与 Node.js 端的 glTF 资产处理管线，用于合并网格/材质、Draco/Meshopt 压缩、KTX2 纹理解码转换与自动生成 LOD。
- **AI 必读核心路径**：`glTF-Transform/packages/functions/src/`（含 `simplify.ts`、`textureCompress.ts`、`join.ts`、`dedup.ts`、`instance.ts`）

#### 23. `meshoptimizer`
- **开源地址**：https://github.com/zeux/meshoptimizer
- **作用**：网格减面（Simplifier）、顶点缓存优化与 Meshlets 构建算法库（可用于生成 TLOU2 规范的 LOD0–LOD3）。
- **AI 必读核心路径**：`meshoptimizer/js/meshopt_simplifier.js`、`meshoptimizer/js/meshopt_decoder.js`
- **禁止读取区**：除非改底层算法，否则跳过 `src/*.cpp`。

#### 24. `basis_universal`
- **开源地址**：https://github.com/BinomialLLC/basis_universal
- **作用**：KTX2（UASTC / ETC1S）GPU 显存压缩纹理转码器源码。
- **AI 必读核心路径**：`basis_universal/webgl/transcoder/`
- **禁止读取区**：`basis_universal/encoder/`、`basis_universal/test_files/`（体积极大，严禁扫描）。

---

### 四、自然生态植被、藤蔓攀爬、水体与废墟破碎（9 个）

#### 25. `ez-tree`（`@dgreenheck/ez-tree`）
- **开源地址**：https://github.com/dgreenheck/ez-tree
- **作用**：参数化树木与灌木生成器，支持多级树枝递归、树叶簇分布与风场摆动参数导出。
- **AI 必读核心路径**：`ez-tree/src/lib/tree.js`、`ez-tree/src/lib/options.js`、`ez-tree/src/lib/presets/`、`ez-tree/src/lib/shaders/`

#### 26. `IvyGenerator`
- **开源地址**：https://github.com/eliemichel/IvyGenerator
- **作用**：Thomas Luft 常春藤攀爬算法的经典实现，通过趋光性、重力下垂、表面吸附（Adhesion）在建筑外墙、断桥和窗框上自动生长藤蔓。
- **AI 必读核心路径**：`IvyGenerator/src/Ivy.h`、`IvyGenerator/src/Ivy.cpp`（核心生长算法非常精简，适合直接移植为 Three.js + `three-mesh-bvh` 表面吸附生成器）。
- **禁止读取区**：`IvyGenerator/third_party/`。

#### 27. `al-ro-grass`
- **开源地址**：https://github.com/al-ro/al-ro.github.io/tree/master/projects/grass
- **作用**：经典的 Three.js 实例化曲面刀片草地（Blade Grass），包含风场噪波、环境光遮蔽与背光半透明透射（Subsurface Translucency）。
- **AI 必读核心路径**：`al-ro-grass/projects/grass/grass.js`

#### 28. `three-grass-demo`
- **开源地址**：https://github.com/Nitash-Biswas/grass-shader-glsl
- **作用**：简洁的 Three.js GLSL 草地风摆着色器实现参考。
- **AI 必读核心路径**：`three-grass-demo/src/`

#### 29. `three-grass-wind`
- **开源地址**：https://github.com/James-Smyth/three-grass-demo
- **作用**：极简单文件草丛风场波动 Shader 示例。
- **AI 必读核心路径**：`three-grass-wind/index.html`

#### 30. `terra`
- **开源地址**：https://github.com/Spacejack/terra
- **作用**：大规模地形分块与地表多层植被覆盖（树木、灌木、草丛）管理架构参考。
- **AI 必读核心路径**：`terra/src/`

#### 31. `ocean`
- **开源地址**：https://github.com/jbouny/ocean
- **作用**：带法线滚动、太阳高光与平面反射的水面 Shader 实现。
- **AI 必读核心路径**：`ocean/water-material.js`

#### 32. `three-pinata`
- **开源地址**：https://github.com/dgreenheck/three-pinata
- **作用**：专为 Three.js 设计的三维 Voronoi（泰森多边形）网格破碎与断裂面缝合库，适合将完好建筑构件切碎成坍塌废墟。
- **AI 必读核心路径**：`three-pinata/src/lib/`

#### 33. `three-bvh-csg`
- **开源地址**：https://github.com/gkjohnson/three-bvh-csg
- **作用**：基于 BVH 加速的高性能三维布尔运算（交、并、差）库，适合在规整白盒墙面、天花板上直接“啃”出坍塌破洞与不规则缺口。
- **AI 必读核心路径**：`three-bvh-csg/src/core/Evaluator.js`、`three-bvh-csg/src/objects/Brush.js`、`three-bvh-csg/src/index.js`

---

### 五、物理引擎、绳索模拟、角色控制器、ALS/Lyra 运动系统与动作匹配（7 个）

#### 34. `Godot-Locomotion`（**Godot ALS V4 + UE5 Lyra 全量精确移植库**）
- **开源地址**：https://github.com/cc8887/Godot-Locomotion
- **作用**：将虚幻引擎著名的 **ALS V4（Advanced Locomotion System）** 与 **UE5 Lyra Shooter 动画/角色运动系统** 完整、逐帧级精确移植出来的工程仓库。最关键的是其核心算法全部抽离在**纯无引擎依赖的 `src/Als.Core`（C#）**中，并且自带 **Node.js Web 端动画导出脚本（`tools/web_export/export_web_animations.mjs`）**！非常适合直接移植到 Three.js 作为《最后生还者2》级别的角色运动、持枪分层与攀爬翻越底座：
  - **Mantle（高/低矮墙攀爬翻越）**：含距离匹配（Distance Matching）、避障接触曲线、平台局部锚点双手支撑 IK、Motion Warping 与 Root Motion 合成。
  - **Locomotion（全身运动与持枪分层）**：含 Unarmed / Pistol / Rifle 装备动画层切换、Orientation Warping（朝向扭曲）、Stride Warping（步幅扭曲）、Inertialization（惯性化无缝过渡）、起停 Pivot 转向、蹲伏（Crouch）、翻滚（Roll）、Ragdoll 布娃娃倒地起身恢复。
  - **双足/双手程序化 IK**：含台阶/斜坡/高低差地形的 Foot Placement / Foot Lock / TwoBoneIK 以及持枪左手握持 Hand IK Retargeting。
  - **Web 端轻量化动画导出**：`export_web_animations.mjs` 可直接读取 `assets/config/raw_sequences/` 下的原始动画 JSON，剥离 30 根手指骨，转换为 **38 骨右手坐标系（米制）Web 动画包**。
- **AI 必读核心路径**：
  - Web 38 骨动画导出脚本：`Godot-Locomotion/tools/web_export/export_web_animations.mjs`
  - 攀爬翻越（Mantle）与动作状态机：`Godot-Locomotion/src/Als.Core/Actions/`（`AlsMantling*.cs`、`AlsMotionWarpingRuntime.cs`、`AlsRollingGameplay.cs`、`AlsDynamicMontageRuntime.cs`）
  - 步态、IK、惯性化与持枪分层：`Godot-Locomotion/src/Als.Core/Locomotion/`（`AlsFootIkRuntime.cs`、`AlsHandIkRetargeting.cs`、`AlsInertialization.cs`、`AlsDistanceMatching.cs`、`AlsCharacterGroundMovement.cs`、`AlsCharacterAirMovement.cs`、`AlsCharacterFloorProbe.cs`）
  - 架构设计契约：`Godot-Locomotion/docs/architecture/als-mantle-contact-control.md`、`als-root-motion-policy.md`
  - 运动参数配置：`Godot-Locomotion/assets/config/als_animation_settings.json`、`p3_locomotion_settings.json`
- **禁止读取区**：`Godot-Locomotion/assets/config/raw_sequences/*.json`（含数百个原始动画序列数据，单文件极大，除导出脚本外严禁 AI 直接 `Read`）、`Godot-Locomotion/docs/verification/`（数百篇历史测试报告）、`Godot-Locomotion/docs/history/`。

#### 35. `rapier.js`
- **开源地址**：https://github.com/dimforge/rapier.js
- **作用**：Rust 编写的 WebAssembly 物理引擎，提供 `KinematicCharacterController`（胶囊体移动、自动上台阶、斜坡滑落）、OBB 定向包围盒碰撞与 Sensor 触发体积。
- **AI 必读核心路径**：`rapier.js/src.ts/control/character_controller.ts`、`rapier.js/src.ts/geometry/collider.ts`、`rapier.js/src.ts/pipeline/world.ts`
- **禁止读取区**：`rapier.js/rapier/`（Rust 子模块）、`rapier.js/testbed3d/`。

#### 36. `ammo.js`
- **开源地址**：https://github.com/kripken/ammo.js
- **作用**：Bullet 物理引擎 Web 移植版，重点参考其 `btSoftBody` 软体与绳索（Rope / Cable）约束接口。
- **AI 必读核心路径**：`ammo.js/ammo.idl`、`ammo.js/examples/webgl_demo_softbody_rope/index.html`
- **禁止读取区**：`ammo.js/builds/`（编译后的巨型单文件，严禁 `Read`）、`ammo.js/bullet/`。

#### 37. `ecctrl`
- **开源地址**：https://github.com/pmndrs/ecctrl
- **作用**：基于 Rapier 的第三人称胶囊体角色控制器，包含弹簧臂防穿墙相机、斜坡检测、跳跃缓冲与状态切换。
- **AI 必读核心路径**：`ecctrl/src/character/`、`ecctrl/src/camera.ts`、`ecctrl/src/animation.ts`

#### 38. `CharacterController`（`Sketchbook`）
- **开源地址**：https://github.com/swift502/Sketchbook
- **作用**：完整的 Three.js 第三人称角色状态机架构参考（含慢走、冲刺、掉落、上下文进入载具状态机）。
- **AI 必读核心路径**：`CharacterController/src/ts/characters/Character.ts`、`CharacterController/src/ts/characters/character_states/`

#### 39. `MotionMatching-Web`
- **开源地址**：https://github.com/JLPM22/MotionMatching
- **作用**：Web / Three.js 端的动作匹配（Motion Matching）完整实现，用于复刻 TLOU2 标志性的无状态机丝滑步伐、转身与跨越衔接。
- **AI 必读核心路径**：`MotionMatching-Web/src/`

#### 40. `Motion-Matching`
- **开源地址**：https://github.com/orangeduck/Motion-Matching
- **作用**：Daniel Holden（`orangeduck`）的经典 Motion Matching 与 Inertialization（惯性化动画过渡）核心数学与特征匹配源码。
- **AI 必读核心路径**：`Motion-Matching/resources/motion_matching.cpp`、`Motion-Matching/resources/spring.h`、`Motion-Matching/resources/quat.h`

---

### 六、潜行 AI、3D 导航网格（含翻越/爬梯链接）与空间音频（5 个）

#### 41. `recast-navigation-js`
- **开源地址**：https://github.com/isaac-mason/recast-navigation-js
- **作用**：Recast & Detour 的 Wasm 移植版，支持多层室内外 `NavMesh` 自动烘焙、`TileCache` 动态障碍物（推开垃圾箱/开门），以及对应 `VaultLow`/`ClimbLedge`/`GapJump`/`Ladder` 的 **`OffMeshConnection`（离网通行链接）**。
- **AI 必读核心路径**：
  - Three.js 集成：`recast-navigation-js/packages/recast-navigation-three/src/`
  - 生成器与 OffMeshLinks：`recast-navigation-js/packages/recast-navigation-generators/src/`
  - 核心寻路与 Crowd：`recast-navigation-js/packages/recast-navigation-core/src/`

#### 42. `three-pathfinding`
- **开源地址**：https://github.com/donmccurdy/three-pathfinding
- **作用**：纯 JS 轻量级 Three.js 导航网格寻路器，适合单层简单区域的快速原型验证。
- **AI 必读核心路径**：`three-pathfinding/src/Pathfinding.js`、`three-pathfinding/src/PathfindingHelper.js`

#### 43. `yuka`
- **开源地址**：https://github.com/Mugen87/yuka
- **作用**：专为 Three.js 设计的游戏 AI 框架，内置视线遮挡感知（`Vision`）、记录玩家最后出现残影的记忆系统（`MemorySystem`）、行为树、有限状态机与战术掩体评估。
- **AI 必读核心路径**：
  - 视觉与记忆感知：`yuka/src/perception/vision/Vision.js`、`yuka/src/perception/memory/MemorySystem.js`
  - 状态机与目标驱动：`yuka/src/fsm/StateMachine.js`、`yuka/src/goal/`
  - 转向与编队包抄：`yuka/src/steering/`

#### 44. `resonance-audio-web-sdk`
- **开源地址**：https://github.com/resonance-audio/resonance-audio-web-sdk
- **作用**：Google 开源 3D 空间音频 SDK，支持根据房间尺寸与墙体材质（混凝土、玻璃、水面、砖墙）自动计算早期反射与混响，支持墙体遮挡衰减。
- **AI 必读核心路径**：`resonance-audio-web-sdk/src/resonance-audio.js`、`resonance-audio-web-sdk/src/source.js`、`resonance-audio-web-sdk/src/room.js`、`resonance-audio-web-sdk/src/utils.js`（内含完整材质吸音系数表）

#### 45. `omnitone`
- **开源地址**：https://github.com/GoogleChrome/omnitone
- **作用**：基于 Web Audio API 的 Ambisonic 双耳空间音频解码与头部旋转追踪渲染器。
- **AI 必读核心路径**：`omnitone/src/`

---

### 七、WebGPU 性能分析与过场动画编辑器（2 个）

#### 46. `stats-gl`
- **开源地址**：https://github.com/RenaudRohlinger/stats-gl
- **作用**：专为 `WebGPURenderer` 打造的性能监控器，原生支持 GPU Timestamp Query、Compute Pass 耗时统计与 TSL 节点调试。
- **AI 必读核心路径**：`stats-gl/lib/main.ts`、`stats-gl/lib/statsGLNode.ts`、`stats-gl/lib/profiler.ts`

#### 47. `theatre`
- **开源地址**：https://github.com/theatre-js/theatre
- **作用**：可视化关键帧时间轴与运镜编辑器，适合制作 TLOU2 无缝过场转场、工作台升级改枪特写运镜、开保险箱与拉发电机镜头动画。
- **AI 必读核心路径**：`theatre/packages/core/src/`、`theatre/packages/studio/src/`
- **禁止读取区**：`theatre/examples/`、`theatre/packages/r3f/`（除非使用 React Three Fiber）。

---

### 八、程序化 3D 资产生成与工程级参数化建模（代码写几何 + 节点写材质）（7 个）

#### 48. `infinigen`（**普林斯顿开源程序化 3D 场景、室内道具与自然资产生成框架**）
- **开源地址**：https://github.com/princeton-vl/infinigen
- **作用**：目前最强大的基于 Python + Blender（`bpy` / Geometry Nodes / Shader Nodes）的开源程序化 3D 资产与场景生成器。大量采用纯 Python 代码生成自然环境（树木、蕨类、岩石、蘑菇、杂草）、建筑结构（门、窗、楼梯、墙体）、室内家具（货架、桌椅、灯具、电器）以及极其丰富的**程序化材质与磨损旧化（Wear & Tear / Rust / Dirt / Wood / Metal / Tiles）**，非常适合直接提取或改写为你的 TLOU2 Prefab 生成脚本。
- **AI 必读核心路径**：
  - 室内外建筑与道具生成脚本：`infinigen/src/infinigen/assets/objects/`（重点看 `windows/`、`elements/` 门墙楼梯、`shelves/`、`tables/`、`seating/`、`appliances/`、`rocks/`、`tropic_plants/` 蕨类、`deformed_trees/`、`mushroom/`、`wall_decorations/`）
  - 程序化 PBR 与旧化磨损材质节点：`infinigen/src/infinigen/assets/materials/`（重点看 `wear_tear/` 旧化磨损、`metal/`、`wood/`、`tiles/`、`ceramic/`、`terrain/`、`plant/`）
  - 节点转 Python 代码核心工具：`infinigen/src/infinigen/core/nodes/`
- **禁止读取区**：`infinigen/tests/`、`infinigen/docs/images/`、`infinigen/src/infinigen/OcMesher/`（C++ 网格化底层）。

#### 49. `bpy-geometry-script`（**Blender Geometry Nodes & Shader Nodes Python 声明式脚本库**）
- **开源地址**：https://github.com/carson-katri/geometry-script
- **作用**：让你直接用清爽的 Python 函数和运算符编写 Blender 的 **Geometry Nodes（几何节点树）** 和 **Shader Nodes（材质节点树，如 Base Color、Roughness、Bump/Normal、Noise/Musgrave/Voronoi 组合）**，告别原生 `bpy.data.node_groups.nodes.new()` 冗长繁琐的连线代码，可批量自动化生成 `.blend` / `.glb` 资产。
- **AI 必读核心路径**：`bpy-geometry-script/shader.py`、`bpy-geometry-script/api/`、`bpy-geometry-script/examples/`、`bpy-geometry-script/code_generator/`

#### 50. `bpy-procedural-pbr`（**Blender 4.3+ 纯 Python 程序化 PBR 材质节点脚本集**）
- **开源地址**：https://github.com/bsaleh1/Blender4.3-PBR
- **作用**：展示如何用纯 `bpy` Python 脚本从零构建兼容 Blender 4.3+ Principled BSDF 的程序化纹理节点树并烘焙导出 PBR 贴图。
- **AI 必读核心路径**：`bpy-procedural-pbr/Blender Texture Scripts/`

#### 51. `3dcodebench`（**AI 代码生成 3D 模型与材质的基准与脚本模板库**）
- **开源地址**：https://github.com/gaoypeng/3dcodebench
- **作用**：聚焦“用 LLM / Python 代码生成 3D 几何模型与材质”的开源评测基准与脚本工程（Benchmarking Agentic Procedural 3D Modeling），包含系统提示词（Prompts）、执行沙箱、多视角视觉反馈评估与任务模板，非常适合作为让 AI 自动编写 Blender 3D 资产脚本时的 Prompt 与验证框架参考。
- **AI 必读核心路径**：`3dcodebench/prompts/`、`3dcodebench/core/`、`3dcodebench/tasks/`、`3dcodebench/data_pipeline/`

#### 52. `cadquery`（**基于 Open CASCADE 的 Python 参数化 B-rep 建模库**）
- **开源地址**：https://github.com/CadQuery/cadquery
- **作用**：无 GUI 依赖的工程级精确参数化建模库，支持严格尺寸控制、布尔运算、倒角（Fillet/Chamfer）、曲线挤出、放样（Loft）与装配体（Assembly）。非常适合用来批量生成**需要严格遵守硬尺寸规范（如 `0.90×2.10m` 门框、标准窗框、铁梯踏棍、保险箱壳体、阀门手轮、通风管道）**的结构白盒或机械零件。
- **AI 必读核心路径**：`cadquery/cadquery/cq.py`、`cadquery/cadquery/sketch.py`、`cadquery/cadquery/assembly.py`、`cadquery/examples/`
- **禁止读取区**：`cadquery/tests/`。

#### 53. `build123d`（**现代 Python 上下文声明式参数化 B-rep 建模库**）
- **开源地址**：https://github.com/gumyr/build123d
- **作用**：基于 Open CASCADE 的新一代 Python 参数化建模库，采用 `with BuildPart():` / `with BuildSketch():` 上下文声明式语法，比传统链式调用更适合 AI 编写复杂的多部件组合结构（如带铆钉的钢梁桥、旋转楼梯、复杂门锁机构、发电机的机械外壳），支持直接导出 `.stl` / `.step` / `.gltf`（配合 mesher）。
- **AI 必读核心路径**：`build123d/src/build123d/build_part.py`、`build_sketch.py`、`build_line.py`、`objects_part.py`、`operations_part.py`、`exporters3d.py`、`build123d/examples/`
- **禁止读取区**：`build123d/tests/`、`build123d/docs/`。

#### 54. `pythonscad`（**支持完整 Python 语法与 SDF/隐式建模的 OpenSCAD 增强版**）
- **开源地址**：https://github.com/pythonscad/pythonscad
- **作用**：在保留经典 OpenSCAD CSG 脚本建模生态的同时，内置完整 Python 语言支持、倒角、挤出与 SDF/隐式曲面建模能力，适合用极简几行 Python 脚本快速生成参数化几何体。
- **AI 必读核心路径**：`pythonscad/examples/Python/`、`pythonscad/examples/Parametric/`
- **禁止读取区**：`pythonscad/src/`（C++ 引擎源码）、`pythonscad/tests/`、`pythonscad/submodules/`。
