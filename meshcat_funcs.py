"""مولّد تلقائياً — مكتبة meshcat لـ APL.

مكتبة meshcat للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية meshcat، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MESHCAT_FUNCS = {
    "ميشكات_انيماتيون_انيماتيون": "meshcat.animation.Animation",
    "ميشكات_انيماتيون_انيماتيون_تراك": "meshcat.animation.AnimationTrack",
    "ميشكات_انيماتيون_انيماتيون_تراك_ضبط_بروبيرتي": "meshcat.animation.AnimationTrack.set_property",
    "ميشكات_انيماتيون_انيماتيون_تراك_لوير": "meshcat.animation.AnimationTrack.lower",
    "ميشكات_انيماتيون_انيماتيون_عند_فرام": "meshcat.animation.Animation.at_frame",
    "ميشكات_انيماتيون_انيماتيون_فرام_فيسواليزير": "meshcat.animation.AnimationFrameVisualizer",
    "ميشكات_انيماتيون_انيماتيون_فرام_فيسواليزير_جلب_كليب": "meshcat.animation.AnimationFrameVisualizer.get_clip",
    "ميشكات_انيماتيون_انيماتيون_فرام_فيسواليزير_ضبط_بروبيرتي": "meshcat.animation.AnimationFrameVisualizer.set_property",
    "ميشكات_انيماتيون_انيماتيون_فرام_فيسواليزير_ضبط_ترانسفورم": "meshcat.animation.AnimationFrameVisualizer.set_transform",
    "ميشكات_انيماتيون_انيماتيون_كليب": "meshcat.animation.AnimationClip",
    "ميشكات_انيماتيون_انيماتيون_كليب_ضبط_بروبيرتي": "meshcat.animation.AnimationClip.set_property",
    "ميشكات_انيماتيون_انيماتيون_كليب_لوير": "meshcat.animation.AnimationClip.lower",
    "ميشكات_انيماتيون_انيماتيون_لوير": "meshcat.animation.Animation.lower",
    "ميشكات_انيماتيون_جس_بوسيتيون": "meshcat.animation.js_position",
    "ميشكات_انيماتيون_جس_كواتيرنيون": "meshcat.animation.js_quaternion",
    "ميشكات_انيماتيون_كونفيرت_فراميس_إلى_فيديو": "meshcat.animation.convert_frames_to_video",
    "ميشكات_ترانسفورماتيونس_اركبال": "meshcat.transformations.Arcball",
    "ميشكات_ترانسفورماتيونس_اركبال_التالي": "meshcat.transformations.Arcball.next",
    "ميشكات_ترانسفورماتيونس_اركبال_بلاك": "meshcat.transformations.Arcball.place",
    "ميشكات_ترانسفورماتيونس_اركبال_دراج": "meshcat.transformations.Arcball.drag",
    "ميشكات_ترانسفورماتيونس_اركبال_دون": "meshcat.transformations.Arcball.down",
    "ميشكات_ترانسفورماتيونس_اركبال_سيتاكسيس": "meshcat.transformations.Arcball.setaxes",
    "ميشكات_ترانسفورماتيونس_اركبال_طبّق_إلى_سفير": "meshcat.transformations.arcball_map_to_sphere",
    "ميشكات_ترانسفورماتيونس_اركبال_كونسترين_إلى_اكسيس": "meshcat.transformations.arcball_constrain_to_axis",
    "ميشكات_ترانسفورماتيونس_اركبال_ماتريكس": "meshcat.transformations.Arcball.matrix",
    "ميشكات_ترانسفورماتيونس_اركبال_نيريست_اكسيس": "meshcat.transformations.arcball_nearest_axis",
    "ميشكات_ترانسفورماتيونس_افين_ماتريكس_فروم_بوينتس": "meshcat.transformations.affine_matrix_from_points",
    "ميشكات_ترانسفورماتيونس_انجل_بيتوين_فيكتورس": "meshcat.transformations.angle_between_vectors",
    "ميشكات_ترانسفورماتيونس_بروجيكتيون_فروم_ماتريكس": "meshcat.transformations.projection_from_matrix",
    "ميشكات_ترانسفورماتيونس_بروجيكتيون_ماتريكس": "meshcat.transformations.projection_matrix",
    "ميشكات_ترانسفورماتيونس_ترجمة_فروم_ماتريكس": "meshcat.transformations.translation_from_matrix",
    "ميشكات_ترانسفورماتيونس_ترجمة_ماتريكس": "meshcat.transformations.translation_matrix",
    "ميشكات_ترانسفورماتيونس_ديكومبوس_ماتريكس": "meshcat.transformations.decompose_matrix",
    "ميشكات_ترانسفورماتيونس_روتاتيون_فروم_ماتريكس": "meshcat.transformations.rotation_from_matrix",
    "ميشكات_ترانسفورماتيونس_روتاتيون_ماتريكس": "meshcat.transformations.rotation_matrix",
    "ميشكات_ترانسفورماتيونس_ريفليكتيون_فروم_ماتريكس": "meshcat.transformations.reflection_from_matrix",
    "ميشكات_ترانسفورماتيونس_ريفليكتيون_ماتريكس": "meshcat.transformations.reflection_matrix",
    "ميشكات_ترانسفورماتيونس_سكال_فروم_ماتريكس": "meshcat.transformations.scale_from_matrix",
    "ميشكات_ترانسفورماتيونس_سكال_ماتريكس": "meshcat.transformations.scale_matrix",
    "ميشكات_ترانسفورماتيونس_سوبيريمبوسيتيون_ماتريكس": "meshcat.transformations.superimposition_matrix",
    "ميشكات_ترانسفورماتيونس_شير_فروم_ماتريكس": "meshcat.transformations.shear_from_matrix",
    "ميشكات_ترانسفورماتيونس_شير_ماتريكس": "meshcat.transformations.shear_matrix",
    "ميشكات_ترانسفورماتيونس_عشوائي_روتاتيون_ماتريكس": "meshcat.transformations.random_rotation_matrix",
    "ميشكات_ترانسفورماتيونس_عشوائي_فيكتور": "meshcat.transformations.random_vector",
    "ميشكات_ترانسفورماتيونس_عشوائي_كواتيرنيون": "meshcat.transformations.random_quaternion",
    "ميشكات_ترانسفورماتيونس_فيكتور_ضرب": "meshcat.transformations.vector_product",
    "ميشكات_ترانسفورماتيونس_فيكتور_نورم": "meshcat.transformations.vector_norm",
    "ميشكات_ترانسفورماتيونس_كليب_ماتريكس": "meshcat.transformations.clip_matrix",
    "ميشكات_ترانسفورماتيونس_كواتيرنيون_اباوت_اكسيس": "meshcat.transformations.quaternion_about_axis",
    "ميشكات_ترانسفورماتيونس_كواتيرنيون_ريل": "meshcat.transformations.quaternion_real",
    "ميشكات_ترانسفورماتيونس_كواتيرنيون_سليرب": "meshcat.transformations.quaternion_slerp",
    "ميشكات_ترانسفورماتيونس_كواتيرنيون_فروم_ماتريكس": "meshcat.transformations.quaternion_from_matrix",
    "ميشكات_ترانسفورماتيونس_كواتيرنيون_فروم_يولير": "meshcat.transformations.quaternion_from_euler",
    "ميشكات_ترانسفورماتيونس_كواتيرنيون_كونجوجات": "meshcat.transformations.quaternion_conjugate",
    "ميشكات_ترانسفورماتيونس_كواتيرنيون_ماتريكس": "meshcat.transformations.quaternion_matrix",
    "ميشكات_ترانسفورماتيونس_كواتيرنيون_مولتيبلي": "meshcat.transformations.quaternion_multiply",
    "ميشكات_ترانسفورماتيونس_كواتيرنيون_يماج": "meshcat.transformations.quaternion_imag",
    "ميشكات_ترانسفورماتيونس_كواتيرنيون_ينفيرس": "meshcat.transformations.quaternion_inverse",
    "ميشكات_ترانسفورماتيونس_كومبوس_ماتريكس": "meshcat.transformations.compose_matrix",
    "ميشكات_ترانسفورماتيونس_كونكاتينات_ماتريسيس": "meshcat.transformations.concatenate_matrices",
    "ميشكات_ترانسفورماتيونس_هل_سام_ترانسفورم": "meshcat.transformations.is_same_transform",
    "ميشكات_ترانسفورماتيونس_ورثوجوناليزاتيون_ماتريكس": "meshcat.transformations.orthogonalization_matrix",
    "ميشكات_ترانسفورماتيونس_ونيت_فيكتور": "meshcat.transformations.unit_vector",
    "ميشكات_ترانسفورماتيونس_يدينتيتي_ماتريكس": "meshcat.transformations.identity_matrix",
    "ميشكات_ترانسفورماتيونس_ينفيرس_ماتريكس": "meshcat.transformations.inverse_matrix",
    "ميشكات_ترانسفورماتيونس_يولير_فروم_كواتيرنيون": "meshcat.transformations.euler_from_quaternion",
    "ميشكات_ترانسفورماتيونس_يولير_فروم_ماتريكس": "meshcat.transformations.euler_from_matrix",
    "ميشكات_ترانسفورماتيونس_يولير_ماتريكس": "meshcat.transformations.euler_matrix",
    "ميشكات_جيوميتري_باك_نومبي_اري": "meshcat.geometry.pack_numpy_array",
    "ميشكات_جيوميتري_بنج_يماج": "meshcat.geometry.PngImage",
    "ميشكات_جيوميتري_بنج_يماج_فروم_ملف": "meshcat.geometry.PngImage.from_file",
    "ميشكات_جيوميتري_بنج_يماج_لوير": "meshcat.geometry.PngImage.lower",
    "ميشكات_جيوميتري_بوكس": "meshcat.geometry.Box",
    "ميشكات_جيوميتري_بوكس_لوير": "meshcat.geometry.Box.lower",
    "ميشكات_جيوميتري_بوينت_كلاود": "meshcat.geometry.PointCloud",
    "ميشكات_جيوميتري_بوينتس": "meshcat.geometry.Points",
    "ميشكات_جيوميتري_بوينتس_جيوميتري": "meshcat.geometry.PointsGeometry",
    "ميشكات_جيوميتري_بوينتس_جيوميتري_لوير": "meshcat.geometry.PointsGeometry.lower",
    "ميشكات_جيوميتري_بوينتس_ماتيريال": "meshcat.geometry.PointsMaterial",
    "ميشكات_جيوميتري_بوينتس_ماتيريال_لوير": "meshcat.geometry.PointsMaterial.lower",
    "ميشكات_جيوميتري_بيانات_فروم_تدفق": "meshcat.geometry.data_from_stream",
    "ميشكات_جيوميتري_بيرسبيكتيف_كاميرا": "meshcat.geometry.PerspectiveCamera",
    "ميشكات_جيوميتري_بيرسبيكتيف_كاميرا_لوير": "meshcat.geometry.PerspectiveCamera.lower",
    "ميشكات_جيوميتري_ترياد": "meshcat.geometry.triad",
    "ميشكات_جيوميتري_تريانجولار_ميش_جيوميتري": "meshcat.geometry.TriangularMeshGeometry",
    "ميشكات_جيوميتري_تريانجولار_ميش_جيوميتري_لوير": "meshcat.geometry.TriangularMeshGeometry.lower",
    "ميشكات_جيوميتري_تيكستور": "meshcat.geometry.Texture",
    "ميشكات_جيوميتري_ثريجس_نوع": "meshcat.geometry.threejs_type",
    "ميشكات_جيوميتري_جينيريك_تيكستور": "meshcat.geometry.GenericTexture",
    "ميشكات_جيوميتري_جينيريك_تيكستور_لوير": "meshcat.geometry.GenericTexture.lower",
    "ميشكات_جيوميتري_جينيريك_ماتيريال": "meshcat.geometry.GenericMaterial",
    "ميشكات_جيوميتري_جينيريك_ماتيريال_لوير": "meshcat.geometry.GenericMaterial.lower",
    "ميشكات_جيوميتري_جيوميتري": "meshcat.geometry.Geometry",
    "ميشكات_جيوميتري_جيوميتري_ينترينسيك_ترانسفورم": "meshcat.geometry.Geometry.intrinsic_transform",
    "ميشكات_جيوميتري_داي_ميش_جيوميتري": "meshcat.geometry.DaeMeshGeometry",
    "ميشكات_جيوميتري_داي_ميش_جيوميتري_فروم_تدفق": "meshcat.geometry.DaeMeshGeometry.from_stream",
    "ميشكات_جيوميتري_داي_ميش_جيوميتري_فروم_ملف": "meshcat.geometry.DaeMeshGeometry.from_file",
    "ميشكات_جيوميتري_ريفيرينك_سين_يليمينت": "meshcat.geometry.ReferenceSceneElement",
    "ميشكات_جيوميتري_ريفيرينك_سين_يليمينت_لوير_ين_وبجيكت": "meshcat.geometry.ReferenceSceneElement.lower_in_object",
    "ميشكات_جيوميتري_ستل_ميش_جيوميتري": "meshcat.geometry.StlMeshGeometry",
    "ميشكات_جيوميتري_ستل_ميش_جيوميتري_فروم_تدفق": "meshcat.geometry.StlMeshGeometry.from_stream",
    "ميشكات_جيوميتري_ستل_ميش_جيوميتري_فروم_ملف": "meshcat.geometry.StlMeshGeometry.from_file",
    "ميشكات_جيوميتري_سطر": "meshcat.geometry.Line",
    "ميشكات_جيوميتري_سطر_باسيك_ماتيريال": "meshcat.geometry.LineBasicMaterial",
    "ميشكات_جيوميتري_سطر_سيجمينتس": "meshcat.geometry.LineSegments",
    "ميشكات_جيوميتري_سطر_لوب": "meshcat.geometry.LineLoop",
    "ميشكات_جيوميتري_سفير": "meshcat.geometry.Sphere",
    "ميشكات_جيوميتري_سفير_لوير": "meshcat.geometry.Sphere.lower",
    "ميشكات_جيوميتري_سيليندير": "meshcat.geometry.Cylinder",
    "ميشكات_جيوميتري_سيليندير_لوير": "meshcat.geometry.Cylinder.lower",
    "ميشكات_جيوميتري_سين_يليمينت": "meshcat.geometry.SceneElement",
    "ميشكات_جيوميتري_عنصر_حجم": "meshcat.geometry.item_size",
    "ميشكات_جيوميتري_ماتيريال": "meshcat.geometry.Material",
    "ميشكات_جيوميتري_ميش": "meshcat.geometry.Mesh",
    "ميشكات_جيوميتري_ميش_باسيك_ماتيريال": "meshcat.geometry.MeshBasicMaterial",
    "ميشكات_جيوميتري_ميش_تون_ماتيريال": "meshcat.geometry.MeshToonMaterial",
    "ميشكات_جيوميتري_ميش_جيوميتري": "meshcat.geometry.MeshGeometry",
    "ميشكات_جيوميتري_ميش_جيوميتري_لوير": "meshcat.geometry.MeshGeometry.lower",
    "ميشكات_جيوميتري_ميش_فونج_ماتيريال": "meshcat.geometry.MeshPhongMaterial",
    "ميشكات_جيوميتري_ميش_لامبيرت_ماتيريال": "meshcat.geometry.MeshLambertMaterial",
    "ميشكات_جيوميتري_وبج_ميش_جيوميتري": "meshcat.geometry.ObjMeshGeometry",
    "ميشكات_جيوميتري_وبج_ميش_جيوميتري_فروم_تدفق": "meshcat.geometry.ObjMeshGeometry.from_stream",
    "ميشكات_جيوميتري_وبج_ميش_جيوميتري_فروم_ملف": "meshcat.geometry.ObjMeshGeometry.from_file",
    "ميشكات_جيوميتري_وبجيكت": "meshcat.geometry.Object",
    "ميشكات_جيوميتري_وبجيكت_لوير": "meshcat.geometry.Object.lower",
    "ميشكات_جيوميتري_ورثوجرافيك_كاميرا": "meshcat.geometry.OrthographicCamera",
    "ميشكات_جيوميتري_ورثوجرافيك_كاميرا_لوير": "meshcat.geometry.OrthographicCamera.lower",
    "ميشكات_جيوميتري_يليبسويد": "meshcat.geometry.Ellipsoid",
    "ميشكات_جيوميتري_يليبسويد_ينترينسيك_ترانسفورم": "meshcat.geometry.Ellipsoid.intrinsic_transform",
    "ميشكات_جيوميتري_يماج": "meshcat.geometry.Image",
    "ميشكات_جيوميتري_يماج_تيكستور": "meshcat.geometry.ImageTexture",
    "ميشكات_جيوميتري_يماج_تيكستور_لوير": "meshcat.geometry.ImageTexture.lower",
    "ميشكات_سيرفيرس_تري_تري_نود": "meshcat.servers.tree.TreeNode",
    "ميشكات_سيرفيرس_تري_جد_نود": "meshcat.servers.tree.find_node",
    "ميشكات_سيرفيرس_تري_والك": "meshcat.servers.tree.walk",
    "ميشكات_سيرفيرس_زمقسيرفير_ZMQ_ويب_سوكيت_بريدج": "meshcat.servers.zmqserver.ZMQWebSocketBridge",
    "ميشكات_سيرفيرس_زمقسيرفير_ZMQ_ويب_سوكيت_بريدج_انتظار_فور_ويبسوكيتس": "meshcat.servers.zmqserver.ZMQWebSocketBridge.wait_for_websockets",
    "ميشكات_سيرفيرس_زمقسيرفير_ZMQ_ويب_سوكيت_بريدج_سيتوب_زمق": "meshcat.servers.zmqserver.ZMQWebSocketBridge.setup_zmq",
    "ميشكات_سيرفيرس_زمقسيرفير_ZMQ_ويب_سوكيت_بريدج_سيند_سين": "meshcat.servers.zmqserver.ZMQWebSocketBridge.send_scene",
    "ميشكات_سيرفيرس_زمقسيرفير_ZMQ_ويب_سوكيت_بريدج_سيند_يماج": "meshcat.servers.zmqserver.ZMQWebSocketBridge.send_image",
    "ميشكات_سيرفيرس_زمقسيرفير_ZMQ_ويب_سوكيت_بريدج_شغّل": "meshcat.servers.zmqserver.ZMQWebSocketBridge.run",
    "ميشكات_سيرفيرس_زمقسيرفير_ZMQ_ويب_سوكيت_بريدج_فوروارد_إلى_ويبسوكيتس": "meshcat.servers.zmqserver.ZMQWebSocketBridge.forward_to_websockets",
    "ميشكات_سيرفيرس_زمقسيرفير_ZMQ_ويب_سوكيت_بريدج_ماك_اب": "meshcat.servers.zmqserver.ZMQWebSocketBridge.make_app",
    "ميشكات_سيرفيرس_زمقسيرفير_ZMQ_ويب_سوكيت_بريدج_هاندل_زمق": "meshcat.servers.zmqserver.ZMQWebSocketBridge.handle_zmq",
    "ميشكات_سيرفيرس_زمقسيرفير_إنشاء_كوماند": "meshcat.servers.zmqserver.create_command",
    "ميشكات_سيرفيرس_زمقسيرفير_بدء_زمق_سيرفير_اس_سوبروسيس": "meshcat.servers.zmqserver.start_zmq_server_as_subprocess",
    "ميشكات_سيرفيرس_زمقسيرفير_جد_افيلابل_بورت": "meshcat.servers.zmqserver.find_available_port",
    "ميشكات_سيرفيرس_زمقسيرفير_ستاتيك_ملف_هاندلير_نو_ذاكرة_مؤقتة": "meshcat.servers.zmqserver.StaticFileHandlerNoCache",
    "ميشكات_سيرفيرس_زمقسيرفير_ستاتيك_ملف_هاندلير_نو_ذاكرة_مؤقتة_ضبط_يكسترا_هيديرس": "meshcat.servers.zmqserver.StaticFileHandlerNoCache.set_extra_headers",
    "ميشكات_سيرفيرس_زمقسيرفير_طابق_زمق_ورل": "meshcat.servers.zmqserver.match_zmq_url",
    "ميشكات_سيرفيرس_زمقسيرفير_طابق_ويب_ورل": "meshcat.servers.zmqserver.match_web_url",
    "ميشكات_سيرفيرس_زمقسيرفير_كابتور": "meshcat.servers.zmqserver.capture",
    "ميشكات_سيرفيرس_زمقسيرفير_مين": "meshcat.servers.zmqserver.main",
    "ميشكات_سيرفيرس_زمقسيرفير_ويب_سوكيت_هاندلير": "meshcat.servers.zmqserver.WebSocketHandler",
    "ميشكات_سيرفيرس_زمقسيرفير_ويب_سوكيت_هاندلير_افتح": "meshcat.servers.zmqserver.WebSocketHandler.open",
    "ميشكات_سيرفيرس_زمقسيرفير_ويب_سوكيت_هاندلير_عند_أغلق": "meshcat.servers.zmqserver.WebSocketHandler.on_close",
    "ميشكات_سيرفيرس_زمقسيرفير_ويب_سوكيت_هاندلير_عند_ميساج": "meshcat.servers.zmqserver.WebSocketHandler.on_message",
    "ميشكات_فيسواليزير_سركدوك_يسكاب": "meshcat.visualizer.srcdoc_escape",
    "ميشكات_فيسواليزير_فيسواليزير": "meshcat.visualizer.Visualizer",
    "ميشكات_فيسواليزير_فيسواليزير_أغلق": "meshcat.visualizer.Visualizer.close",
    "ميشكات_فيسواليزير_فيسواليزير_احذف": "meshcat.visualizer.Visualizer.delete",
    "ميشكات_فيسواليزير_فيسواليزير_افتح": "meshcat.visualizer.Visualizer.open",
    "ميشكات_فيسواليزير_فيسواليزير_انتظار": "meshcat.visualizer.Visualizer.wait",
    "ميشكات_فيسواليزير_فيسواليزير_جلب_يماج": "meshcat.visualizer.Visualizer.get_image",
    "ميشكات_فيسواليزير_فيسواليزير_جوبيتير_سيل": "meshcat.visualizer.Visualizer.jupyter_cell",
    "ميشكات_فيسواليزير_فيسواليزير_ريندير_ستاتيك": "meshcat.visualizer.Visualizer.render_static",
    "ميشكات_فيسواليزير_فيسواليزير_ستاتيك_هتمل": "meshcat.visualizer.Visualizer.static_html",
    "ميشكات_فيسواليزير_فيسواليزير_ضبط_انيماتيون": "meshcat.visualizer.Visualizer.set_animation",
    "ميشكات_فيسواليزير_فيسواليزير_ضبط_بروبيرتي": "meshcat.visualizer.Visualizer.set_property",
    "ميشكات_فيسواليزير_فيسواليزير_ضبط_ترانسفورم": "meshcat.visualizer.Visualizer.set_transform",
    "ميشكات_فيسواليزير_فيسواليزير_ضبط_وبجيكت": "meshcat.visualizer.Visualizer.set_object",
    "ميشكات_فيسواليزير_فيسواليزير_عرض_ينتو": "meshcat.visualizer.Visualizer.view_into",
    "ميشكات_فيسواليزير_فيسواليزير_ورل": "meshcat.visualizer.Visualizer.url",
    "ميشكات_فيسواليزير_فيوير_نافذة": "meshcat.visualizer.ViewerWindow",
    "ميشكات_فيسواليزير_فيوير_نافذة_افتح": "meshcat.visualizer.ViewerWindow.open",
    "ميشكات_فيسواليزير_فيوير_نافذة_انتظار": "meshcat.visualizer.ViewerWindow.wait",
    "ميشكات_فيسواليزير_فيوير_نافذة_جلب_سين": "meshcat.visualizer.ViewerWindow.get_scene",
    "ميشكات_فيسواليزير_فيوير_نافذة_جلب_يماج": "meshcat.visualizer.ViewerWindow.get_image",
    "ميشكات_فيسواليزير_فيوير_نافذة_ريكويست_ويب_ورل": "meshcat.visualizer.ViewerWindow.request_web_url",
    "ميشكات_فيسواليزير_فيوير_نافذة_سيند": "meshcat.visualizer.ViewerWindow.send",
    "ميشكات_فيسواليزير_فيوير_نافذة_كونيكت_زمق": "meshcat.visualizer.ViewerWindow.connect_zmq",
    "ميشكات_فيوير_اسيتس_مسار": "meshcat.viewer_assets_path",
    "ميشكات_كوماندس_احذف": "meshcat.commands.Delete",
    "ميشكات_كوماندس_احذف_لوير": "meshcat.commands.Delete.lower",
    "ميشكات_كوماندس_ضبط_انيماتيون": "meshcat.commands.SetAnimation",
    "ميشكات_كوماندس_ضبط_انيماتيون_لوير": "meshcat.commands.SetAnimation.lower",
    "ميشكات_كوماندس_ضبط_بروبيرتي": "meshcat.commands.SetProperty",
    "ميشكات_كوماندس_ضبط_بروبيرتي_لوير": "meshcat.commands.SetProperty.lower",
    "ميشكات_كوماندس_ضبط_ترانسفورم": "meshcat.commands.SetTransform",
    "ميشكات_كوماندس_ضبط_ترانسفورم_لوير": "meshcat.commands.SetTransform.lower",
    "ميشكات_كوماندس_ضبط_وبجيكت": "meshcat.commands.SetObject",
    "ميشكات_كوماندس_ضبط_وبجيكت_لوير": "meshcat.commands.SetObject.lower",
    "ميشكات_كوماندس_كابتور_يماج": "meshcat.commands.CaptureImage",
    "ميشكات_كوماندس_كابتور_يماج_لوير": "meshcat.commands.CaptureImage.lower",
    "ميشكات_مسار_مسار": "meshcat.path.Path",
    "ميشكات_مسار_مسار_ألحق": "meshcat.path.Path.append",
    "ميشكات_مسار_مسار_لوير": "meshcat.path.Path.lower",
}

MESHCAT_CONSTS = {
    "ميشكات_سيرفيرس_زمقسيرفير_MAX_محاولات": "meshcat.servers.zmqserver.MAX_ATTEMPTS",
    "ميشكات_سيرفيرس_زمقسيرفير_افتراضي_ZMQ_PORT": "meshcat.servers.zmqserver.DEFAULT_ZMQ_PORT",
    "ميشكات_سيرفيرس_زمقسيرفير_افتراضي_ZMQ_ميثود": "meshcat.servers.zmqserver.DEFAULT_ZMQ_METHOD",
    "ميشكات_سيرفيرس_زمقسيرفير_افتراضي_فيليسيرفير_PORT": "meshcat.servers.zmqserver.DEFAULT_FILESERVER_PORT",
    "ميشكات_سيرفيرس_زمقسيرفير_فيوير_HTML": "meshcat.servers.zmqserver.VIEWER_HTML",
    "ميشكات_سيرفيرس_زمقسيرفير_فيوير_ROOT": "meshcat.servers.zmqserver.VIEWER_ROOT",
}

IMPORT_MODULES = ['meshcat', 'meshcat.animation', 'meshcat.commands', 'meshcat.geometry', 'meshcat.path', 'meshcat.servers.tree', 'meshcat.servers.zmqserver', 'meshcat.transformations', 'meshcat.visualizer']
IMPORT_CHECK = r"(?<![\w.])(?:meshcat)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MESHCAT_HELP = [
    "# meshcat - مكتبة meshcat للغة APL",
]

_MESHCAT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _meshcat_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MESHCAT_CONSTS:
        return MESHCAT_CONSTS[word]
    if word in MESHCAT_FUNCS:
        return MESHCAT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MESHCAT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MESHCAT_TOKEN.sub(_meshcat_replace, text)
