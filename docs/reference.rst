API Reference
=============

.. rubric:: Sub-Packages

Internally, pygfxdawn is structured into several sub-packages that provide the
functionality exposed in the top-level namespace. At times, you may wish to
search the docs of these sub-packages for additional information. In that case,
you can read more about them here:

.. autosummary::
    :toctree: _autosummary/
    :template: custom_module.rst

    pygfxdawn.cameras
    pygfxdawn.controllers
    pygfxdawn.geometries
    pygfxdawn.helpers
    pygfxdawn.materials
    pygfxdawn.objects
    pygfxdawn.renderers
    pygfxdawn.resources
    pygfxdawn.utils

.. rubric:: Public API

The primary way of accessing pygfxdawn is by using the members of its top-level namespace.
Currently this includes the following classes, which comprise the public API:

.. autosummary::

    ~pygfxdawn.cameras.Camera
    ~pygfxdawn.cameras.NDCCamera
    ~pygfxdawn.cameras.ScreenCoordsCamera
    ~pygfxdawn.cameras.PerspectiveCamera
    ~pygfxdawn.cameras.OrthographicCamera

    ~pygfxdawn.controllers.Controller
    ~pygfxdawn.controllers.PanZoomController
    ~pygfxdawn.controllers.OrbitController
    ~pygfxdawn.controllers.TrackballController
    ~pygfxdawn.controllers.FlyController

    ~pygfxdawn.geometries.box_geometry
    ~pygfxdawn.geometries.cylinder_geometry
    ~pygfxdawn.geometries.cone_geometry
    ~pygfxdawn.geometries.sphere_geometry
    ~pygfxdawn.geometries.plane_geometry
    ~pygfxdawn.geometries.Geometry
    ~pygfxdawn.geometries.geometry_from_trimesh
    ~pygfxdawn.geometries.octahedron_geometry
    ~pygfxdawn.geometries.icosahedron_geometry
    ~pygfxdawn.geometries.dodecahedron_geometry
    ~pygfxdawn.geometries.tetrahedron_geometry
    ~pygfxdawn.geometries.torus_knot_geometry
    ~pygfxdawn.geometries.klein_bottle_geometry
    ~pygfxdawn.helpers.AxesHelper
    ~pygfxdawn.helpers.GridHelper
    ~pygfxdawn.helpers.BoxHelper
    ~pygfxdawn.helpers.TransformGizmo
    ~pygfxdawn.helpers.PointLightHelper
    ~pygfxdawn.helpers.DirectionalLightHelper
    ~pygfxdawn.helpers.SpotLightHelper

    ~pygfxdawn.materials.Material
    ~pygfxdawn.materials.material_from_trimesh
    ~pygfxdawn.materials.MeshAbstractMaterial
    ~pygfxdawn.materials.MeshBasicMaterial
    ~pygfxdawn.materials.MeshPhongMaterial
    ~pygfxdawn.materials.MeshNormalMaterial
    ~pygfxdawn.materials.MeshNormalLinesMaterial
    ~pygfxdawn.materials.MeshSliceMaterial
    ~pygfxdawn.materials.MeshStandardMaterial
    ~pygfxdawn.materials.PointsMaterial
    ~pygfxdawn.materials.PointsGaussianBlobMaterial
    ~pygfxdawn.materials.LineMaterial
    ~pygfxdawn.materials.LineThinMaterial
    ~pygfxdawn.materials.LineThinSegmentMaterial
    ~pygfxdawn.materials.LineSegmentMaterial
    ~pygfxdawn.materials.LineArrowMaterial
    ~pygfxdawn.materials.ImageBasicMaterial
    ~pygfxdawn.materials.VolumeBasicMaterial
    ~pygfxdawn.materials.VolumeSliceMaterial
    ~pygfxdawn.materials.VolumeRayMaterial
    ~pygfxdawn.materials.VolumeMipMaterial
    ~pygfxdawn.materials.BackgroundMaterial
    ~pygfxdawn.materials.BackgroundImageMaterial
    ~pygfxdawn.materials.BackgroundSkyboxMaterial
    ~pygfxdawn.materials.TextMaterial

    ~pygfxdawn.objects.WorldObject
    ~pygfxdawn.objects.Group
    ~pygfxdawn.objects.Scene
    ~pygfxdawn.objects.Background
    ~pygfxdawn.objects.Points
    ~pygfxdawn.objects.Line
    ~pygfxdawn.objects.Mesh
    ~pygfxdawn.objects.Image
    ~pygfxdawn.objects.Volume
    ~pygfxdawn.objects.Text
    ~pygfxdawn.objects.MultiText
    ~pygfxdawn.objects.TextBlock
    ~pygfxdawn.objects.InstancedMesh
    ~pygfxdawn.objects.Light
    ~pygfxdawn.objects.PointLight
    ~pygfxdawn.objects.DirectionalLight
    ~pygfxdawn.objects.AmbientLight
    ~pygfxdawn.objects.SpotLight
    ~pygfxdawn.objects.LightShadow
    ~pygfxdawn.objects.DirectionalLightShadow
    ~pygfxdawn.objects.SpotLightShadow
    ~pygfxdawn.objects.PointLightShadow

    ~pygfxdawn.renderers.Renderer
    ~pygfxdawn.renderers.WgpuRenderer
    ~pygfxdawn.renderers.SvgRenderer

    ~pygfxdawn.resources.Resource
    ~pygfxdawn.resources.Buffer
    ~pygfxdawn.resources.Texture
    ~pygfxdawn.resources.TextureMap

    ~pygfxdawn.utils.color.Color
    ~pygfxdawn.utils.load_gltf.load_gltf
    ~pygfxdawn.utils.load_gltf.load_gltf_async
    ~pygfxdawn.utils.load_gltf.load_gltf_mesh
    ~pygfxdawn.utils.load_gltf.load_gltf_mesh_async
    ~pygfxdawn.utils.load_gltf.print_scene_graph
    ~pygfxdawn.utils.load.load_mesh
    ~pygfxdawn.utils.load.load_meshes
    ~pygfxdawn.utils.load.load_scene
    ~pygfxdawn.utils.show.show
    ~pygfxdawn.utils.show.Display
    ~pygfxdawn.utils.viewport.Viewport
    ~pygfxdawn.utils.text.font_manager
    ~pygfxdawn.utils.cm
    ~pygfxdawn.utils.logger
