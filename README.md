# 《最后生还者2》Three.js WebGPU 场景全栈开源项目索引与地址汇总

本仓库收录了在 **Three.js WebGPU（`WebGPURenderer` + `three/tsl`）** 下复刻《最后生还者2》（*The Last of Us Part II*）场景所需的 **54 个开源项目、程序化建模库与精选示例库** 的完整目录索引、AI 低 Token 调用规范与一键拉取脚本。

👉 **AI Agent 调用前请务必先阅读详细索引**：[AI开源库调用目录索引.md](./AI开源库调用目录索引.md)

---

## 54 个开源项目地址速查总表

### 一、TLOU2 原版资产逆向与关卡规范提取（6 个）
1. **TLOU_PSARC_Tool**：https://github.com/amrshaheen61/TLOU_PSARC_Tool — `.psarc` 归档双向解包与重打包
2. **U4.PSARC.Tool**：https://github.com/Ekey/U4.PSARC.Tool — 顽皮狗引擎 PSARC 解包工具
3. **fmt_nd_pak**：https://github.com/alphazolam/fmt_nd_pak — `.pak` 几何体（LOD0–LOD3）、骨骼与贴图提取
4. **nd_pak.bt**：https://github.com/alphazolam/nd_pak.bt — 010 Editor `.pak` 结构二进制模板
5. **tlou-script-disassembler**：https://gist.github.com/aerosoul94/3a2da3cdbef11f4031f19b2a6feaeb5c — 顽皮狗 DC 脚本字节码反汇编器 `dc-disassemble.py`
6. **REA**：本地逆向工程分析工具集

### 二、Three.js WebGPU 渲染管线、TSL 材质、光照探针、Lightmap 与后处理（12 个）
7. **three.js**：https://github.com/mrdoob/three.js — 官方核心源码与 WebGPU / TSL 节点库
8. **threejs-official-examples**：https://github.com/mrdoob/three.js/tree/dev/examples — 官方 Post-processing（Bloom/LUT/SSAO/GTAO/SSGI/SSR）、ShadowMap CSM、Lightmap 与 LightProbe 精选示例
9. **blender-batch-lightmap-baker**：https://github.com/techinz/blender-batch-lightmap-baker — Blender 批量烘焙 Lightmap 导出至 Three.js 工作流
10. **threejs-probes-test**：https://github.com/gillesboisson/threejs-probes-test — 室内外多区域光照探针体积（Irradiance / Reflection Probe Volumes）与 Lightmap 混合
11. **threejs-post-process-example**：https://github.com/Experience-Monks/threejs-post-process-example — 模块化 `EffectComposer` 与 GLSL LUT 电影级调色工程结构
12. **tsl-textures**：https://github.com/boytchev/tsl-textures — 纯 TSL 编写的程序化材质库（混凝土、铁锈、水滴、裂纹、砖墙）
13. **THREE-CustomShaderMaterial**：https://github.com/FarazzShaikh/THREE-CustomShaderMaterial — 自定义 PBR 扩展材质（Triplanar 三平面投射、高度混合）
14. **realism-effects**：https://github.com/0beqz/realism-effects — 屏幕空间全局光照（SSGI）、SVGF 降噪、GTAO、TRAA
15. **screen-space-reflections**：https://github.com/0beqz/screen-space-reflections — 潮湿地面与积水屏幕空间反射（SSR）
16. **three-good-godrays**：https://github.com/Ameobea/three-good-godrays — 温室穹顶与隧道口三维丁达尔体积光
17. **three-gpu-pathtracer**：https://github.com/gkjohnson/three-gpu-pathtracer — 基于 BVH 的 GPU 路径追踪与离线烘焙参考
18. **three-stdlib**：https://github.com/pmndrs/three-stdlib — Three.js 标准工具库与 `SkeletonUtils` 骨骼重定向

### 三、大规模废墟场景流送、实例化、BVH 与资产压缩（6 个）
19. **instanced-mesh**：https://github.com/agargaro/instanced-mesh — `InstancedMesh2` 大规模实例化、BVH 视锥裁剪与多级自动 LOD
20. **three-mesh-bvh**：https://github.com/gkjohnson/three-mesh-bvh — 三角面级 BVH 极速射线检测与网格碰撞（含 WebGPU 支持）
21. **bvh.js**：https://github.com/agargaro/bvh.js — 动态增量式 BVH 空间索引（管理大地图街区 Chunk 流送）
22. **glTF-Transform**：https://github.com/donmccurdy/glTF-Transform — glTF 批处理、合并材质、KTX2 压缩与减面管线
23. **meshoptimizer**：https://github.com/zeux/meshoptimizer — 网格简化与多级 LOD（LOD0–LOD3）生成器
24. **basis_universal**：https://github.com/BinomialLLC/basis_universal — KTX2 / BasisU GPU 显存压缩纹理转码器

### 四、自然生态植被、藤蔓攀爬、水体与废墟破碎（9 个）
25. **ez-tree**：https://github.com/dgreenheck/ez-tree — 参数化树木与灌木生成器
26. **IvyGenerator**：https://github.com/eliemichel/IvyGenerator — Thomas Luft 建筑外墙攀爬常春藤生长算法
27. **al-ro-grass**：https://github.com/al-ro/al-ro.github.io/tree/master/projects/grass — 实例化曲面刀片草地与叶片次表面透射（SSS）
28. **three-grass-demo**：https://github.com/Nitash-Biswas/grass-shader-glsl — GLSL 草地风摆着色器
29. **three-grass-wind**：https://github.com/James-Smyth/three-grass-demo — 极简大面积草丛风场波动示例
30. **terra**：https://github.com/Spacejack/terra — 地形分块与多层植被覆盖架构
31. **ocean**：https://github.com/jbouny/ocean — 水面波纹与平面反射着色器
32. **three-pinata**：https://github.com/dgreenheck/three-pinata — 三维 Voronoi 泰森多边形网格破碎与断裂面缝合
33. **three-bvh-csg**：https://github.com/gkjohnson/three-bvh-csg — 高速网格布尔运算（墙体/楼板坍塌破洞切割）

### 五、物理引擎、绳索模拟、角色控制器、ALS/Lyra 运动系统与动作匹配（7 个）
34. **Godot-Locomotion**：https://github.com/cc8887/Godot-Locomotion — ALS V4 + UE5 Lyra 完整精确移植库（含无引擎依赖 `Als.Core`、Mantle 高低墙攀爬、双足/双手 IK、以及 Web 端 38 骨动画导出器 `export_web_animations.mjs`）
35. **rapier.js**：https://github.com/dimforge/rapier.js — Rust/Wasm 物理引擎（胶囊体移动、OBB 斜放碰撞、Sensor 触发器）
36. **ammo.js**：https://github.com/kripken/ammo.js — Bullet 物理引擎 Web 版（含 `btSoftBody` 绳索与软体物理）
37. **ecctrl**：https://github.com/pmndrs/ecctrl — 基于 Rapier 的第三人称角色与弹簧臂相机控制器
38. **CharacterController**：https://github.com/swift502/Sketchbook — 完整第三人称角色移动与载具交互状态机
39. **MotionMatching-Web**：https://github.com/JLPM22/MotionMatching — Web / Three.js 端动作匹配（Motion Matching）完整实现
40. **Motion-Matching**：https://github.com/orangeduck/Motion-Matching — 经典 Motion Matching 与 Inertialization 惯性化过渡算法源码

### 六、潜行 AI、3D 导航网格（含翻越/爬梯链接）与空间音频（5 个）
41. **recast-navigation-js**：https://github.com/isaac-mason/recast-navigation-js — 多层室内外 NavMesh 烘焙、动态障碍物与 `OffMeshConnection`（翻越/爬梯链接）
42. **three-pathfinding**：https://github.com/donmccurdy/three-pathfinding — 轻量级 Three.js 导航网格寻路器
43. **yuka**：https://github.com/Mugen87/yuka — 游戏 AI 库（视线感知 `Vision`、残影搜寻记忆 `MemorySystem`、状态机与行为树）
44. **resonance-audio-web-sdk**：https://github.com/resonance-audio/resonance-audio-web-sdk — Google 3D 空间音频、房间材质混响与墙体遮挡衰减 SDK
45. **omnitone**：https://github.com/GoogleChrome/omnitone — Web Audio Ambisonic 双耳空间音频解码器

### 七、WebGPU 性能分析与过场动画编辑器（2 个）
46. **stats-gl**：https://github.com/RenaudRohlinger/stats-gl — 支持 WebGPU Timestamp Query 的 CPU/GPU/Compute 性能监控器
47. **theatre**：https://github.com/theatre-js/theatre — 可视化关键帧时间轴与工作台/过场运镜编辑器

### 八、程序化 3D 资产生成与工程级参数化建模（代码写几何 + 节点写材质）（7 个）
48. **infinigen**：https://github.com/princeton-vl/infinigen — 普林斯顿开源程序化 3D 场景、室内外建筑家具、自然植被与旧化磨损材质（Wear & Tear）生成框架
49. **bpy-geometry-script**：https://github.com/carson-katri/geometry-script — Blender Geometry Nodes & Shader Nodes Python 声明式脚本库
50. **bpy-procedural-pbr**：https://github.com/bsaleh1/Blender4.3-PBR — Blender 4.3+ 纯 Python 程序化 PBR 材质节点脚本集
51. **3dcodebench**：https://github.com/gaoypeng/3dcodebench — AI 代码生成 3D 几何模型与材质的评测基准与脚本模板库
52. **cadquery**：https://github.com/CadQuery/cadquery — 基于 Open CASCADE 的 Python 参数化 B-rep 精确尺寸建模库
53. **build123d**：https://github.com/gumyr/build123d — 现代 Python 上下文声明式参数化 B-rep 建模库
54. **pythonscad**：https://github.com/pythonscad/pythonscad — 支持完整 Python 语法与 SDF/隐式建模的 OpenSCAD 增强版
