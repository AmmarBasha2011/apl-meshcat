# مكتبة meshcat للغة APL

مكتبة meshcat للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `meshcat`.

## التثبيت

```
عمار مكتبة تحميل meshcat
```

أو من داخل مشروعك:

```apl
استورد meshcat
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `meshcat`، فلازم تكون متسطبة:

```
pip install meshcat
```

## الكلمات اللي بتضيفها

**203 عنصراً عربياً** (الدوال: 197، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميشكات_انيماتيون_انيماتيون` | `meshcat.animation.Animation` | دالة |
| `ميشكات_انيماتيون_انيماتيون_تراك` | `meshcat.animation.AnimationTrack` | دالة |
| `ميشكات_انيماتيون_انيماتيون_تراك_ضبط_بروبيرتي` | `meshcat.animation.AnimationTrack.set_property` | دالة |
| `ميشكات_انيماتيون_انيماتيون_تراك_لوير` | `meshcat.animation.AnimationTrack.lower` | دالة |
| `ميشكات_انيماتيون_انيماتيون_عند_فرام` | `meshcat.animation.Animation.at_frame` | دالة |
| `ميشكات_انيماتيون_انيماتيون_فرام_فيسواليزير` | `meshcat.animation.AnimationFrameVisualizer` | دالة |
| `ميشكات_انيماتيون_انيماتيون_فرام_فيسواليزير_جلب_كليب` | `meshcat.animation.AnimationFrameVisualizer.get_clip` | دالة |
| `ميشكات_انيماتيون_انيماتيون_فرام_فيسواليزير_ضبط_بروبيرتي` | `meshcat.animation.AnimationFrameVisualizer.set_property` | دالة |
| `ميشكات_انيماتيون_انيماتيون_فرام_فيسواليزير_ضبط_ترانسفورم` | `meshcat.animation.AnimationFrameVisualizer.set_transform` | دالة |
| `ميشكات_انيماتيون_انيماتيون_كليب` | `meshcat.animation.AnimationClip` | دالة |
| `ميشكات_انيماتيون_انيماتيون_كليب_ضبط_بروبيرتي` | `meshcat.animation.AnimationClip.set_property` | دالة |
| `ميشكات_انيماتيون_انيماتيون_كليب_لوير` | `meshcat.animation.AnimationClip.lower` | دالة |
| `ميشكات_انيماتيون_انيماتيون_لوير` | `meshcat.animation.Animation.lower` | دالة |
| `ميشكات_انيماتيون_جس_بوسيتيون` | `meshcat.animation.js_position` | دالة |
| `ميشكات_انيماتيون_جس_كواتيرنيون` | `meshcat.animation.js_quaternion` | دالة |
| `ميشكات_انيماتيون_كونفيرت_فراميس_إلى_فيديو` | `meshcat.animation.convert_frames_to_video` | دالة |
| `ميشكات_ترانسفورماتيونس_اركبال` | `meshcat.transformations.Arcball` | دالة |
| `ميشكات_ترانسفورماتيونس_اركبال_التالي` | `meshcat.transformations.Arcball.next` | دالة |
| `ميشكات_ترانسفورماتيونس_اركبال_بلاك` | `meshcat.transformations.Arcball.place` | دالة |
| `ميشكات_ترانسفورماتيونس_اركبال_دراج` | `meshcat.transformations.Arcball.drag` | دالة |
| `ميشكات_ترانسفورماتيونس_اركبال_دون` | `meshcat.transformations.Arcball.down` | دالة |
| `ميشكات_ترانسفورماتيونس_اركبال_سيتاكسيس` | `meshcat.transformations.Arcball.setaxes` | دالة |
| `ميشكات_ترانسفورماتيونس_اركبال_طبّق_إلى_سفير` | `meshcat.transformations.arcball_map_to_sphere` | دالة |
| `ميشكات_ترانسفورماتيونس_اركبال_كونسترين_إلى_اكسيس` | `meshcat.transformations.arcball_constrain_to_axis` | دالة |
| `ميشكات_ترانسفورماتيونس_اركبال_ماتريكس` | `meshcat.transformations.Arcball.matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_اركبال_نيريست_اكسيس` | `meshcat.transformations.arcball_nearest_axis` | دالة |
| `ميشكات_ترانسفورماتيونس_افين_ماتريكس_فروم_بوينتس` | `meshcat.transformations.affine_matrix_from_points` | دالة |
| `ميشكات_ترانسفورماتيونس_انجل_بيتوين_فيكتورس` | `meshcat.transformations.angle_between_vectors` | دالة |
| `ميشكات_ترانسفورماتيونس_بروجيكتيون_فروم_ماتريكس` | `meshcat.transformations.projection_from_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_بروجيكتيون_ماتريكس` | `meshcat.transformations.projection_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_ترجمة_فروم_ماتريكس` | `meshcat.transformations.translation_from_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_ترجمة_ماتريكس` | `meshcat.transformations.translation_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_ديكومبوس_ماتريكس` | `meshcat.transformations.decompose_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_روتاتيون_فروم_ماتريكس` | `meshcat.transformations.rotation_from_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_روتاتيون_ماتريكس` | `meshcat.transformations.rotation_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_ريفليكتيون_فروم_ماتريكس` | `meshcat.transformations.reflection_from_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_ريفليكتيون_ماتريكس` | `meshcat.transformations.reflection_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_سكال_فروم_ماتريكس` | `meshcat.transformations.scale_from_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_سكال_ماتريكس` | `meshcat.transformations.scale_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_سوبيريمبوسيتيون_ماتريكس` | `meshcat.transformations.superimposition_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_شير_فروم_ماتريكس` | `meshcat.transformations.shear_from_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_شير_ماتريكس` | `meshcat.transformations.shear_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_عشوائي_روتاتيون_ماتريكس` | `meshcat.transformations.random_rotation_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_عشوائي_فيكتور` | `meshcat.transformations.random_vector` | دالة |
| `ميشكات_ترانسفورماتيونس_عشوائي_كواتيرنيون` | `meshcat.transformations.random_quaternion` | دالة |
| `ميشكات_ترانسفورماتيونس_فيكتور_ضرب` | `meshcat.transformations.vector_product` | دالة |
| `ميشكات_ترانسفورماتيونس_فيكتور_نورم` | `meshcat.transformations.vector_norm` | دالة |
| `ميشكات_ترانسفورماتيونس_كليب_ماتريكس` | `meshcat.transformations.clip_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_كواتيرنيون_اباوت_اكسيس` | `meshcat.transformations.quaternion_about_axis` | دالة |
| `ميشكات_ترانسفورماتيونس_كواتيرنيون_ريل` | `meshcat.transformations.quaternion_real` | دالة |
| `ميشكات_ترانسفورماتيونس_كواتيرنيون_سليرب` | `meshcat.transformations.quaternion_slerp` | دالة |
| `ميشكات_ترانسفورماتيونس_كواتيرنيون_فروم_ماتريكس` | `meshcat.transformations.quaternion_from_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_كواتيرنيون_فروم_يولير` | `meshcat.transformations.quaternion_from_euler` | دالة |
| `ميشكات_ترانسفورماتيونس_كواتيرنيون_كونجوجات` | `meshcat.transformations.quaternion_conjugate` | دالة |
| `ميشكات_ترانسفورماتيونس_كواتيرنيون_ماتريكس` | `meshcat.transformations.quaternion_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_كواتيرنيون_مولتيبلي` | `meshcat.transformations.quaternion_multiply` | دالة |
| `ميشكات_ترانسفورماتيونس_كواتيرنيون_يماج` | `meshcat.transformations.quaternion_imag` | دالة |
| `ميشكات_ترانسفورماتيونس_كواتيرنيون_ينفيرس` | `meshcat.transformations.quaternion_inverse` | دالة |
| `ميشكات_ترانسفورماتيونس_كومبوس_ماتريكس` | `meshcat.transformations.compose_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_كونكاتينات_ماتريسيس` | `meshcat.transformations.concatenate_matrices` | دالة |
| `ميشكات_ترانسفورماتيونس_هل_سام_ترانسفورم` | `meshcat.transformations.is_same_transform` | دالة |
| `ميشكات_ترانسفورماتيونس_ورثوجوناليزاتيون_ماتريكس` | `meshcat.transformations.orthogonalization_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_ونيت_فيكتور` | `meshcat.transformations.unit_vector` | دالة |
| `ميشكات_ترانسفورماتيونس_يدينتيتي_ماتريكس` | `meshcat.transformations.identity_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_ينفيرس_ماتريكس` | `meshcat.transformations.inverse_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_يولير_فروم_كواتيرنيون` | `meshcat.transformations.euler_from_quaternion` | دالة |
| `ميشكات_ترانسفورماتيونس_يولير_فروم_ماتريكس` | `meshcat.transformations.euler_from_matrix` | دالة |
| `ميشكات_ترانسفورماتيونس_يولير_ماتريكس` | `meshcat.transformations.euler_matrix` | دالة |
| `ميشكات_جيوميتري_باك_نومبي_اري` | `meshcat.geometry.pack_numpy_array` | دالة |
| `ميشكات_جيوميتري_بنج_يماج` | `meshcat.geometry.PngImage` | دالة |
| `ميشكات_جيوميتري_بنج_يماج_فروم_ملف` | `meshcat.geometry.PngImage.from_file` | دالة |
| `ميشكات_جيوميتري_بنج_يماج_لوير` | `meshcat.geometry.PngImage.lower` | دالة |
| `ميشكات_جيوميتري_بوكس` | `meshcat.geometry.Box` | دالة |
| `ميشكات_جيوميتري_بوكس_لوير` | `meshcat.geometry.Box.lower` | دالة |
| `ميشكات_جيوميتري_بوينت_كلاود` | `meshcat.geometry.PointCloud` | دالة |
| `ميشكات_جيوميتري_بوينتس` | `meshcat.geometry.Points` | دالة |
| `ميشكات_جيوميتري_بوينتس_جيوميتري` | `meshcat.geometry.PointsGeometry` | دالة |
| `ميشكات_جيوميتري_بوينتس_جيوميتري_لوير` | `meshcat.geometry.PointsGeometry.lower` | دالة |
| `ميشكات_جيوميتري_بوينتس_ماتيريال` | `meshcat.geometry.PointsMaterial` | دالة |
| `ميشكات_جيوميتري_بوينتس_ماتيريال_لوير` | `meshcat.geometry.PointsMaterial.lower` | دالة |
| `ميشكات_جيوميتري_بيانات_فروم_تدفق` | `meshcat.geometry.data_from_stream` | دالة |
| `ميشكات_جيوميتري_بيرسبيكتيف_كاميرا` | `meshcat.geometry.PerspectiveCamera` | دالة |
| `ميشكات_جيوميتري_بيرسبيكتيف_كاميرا_لوير` | `meshcat.geometry.PerspectiveCamera.lower` | دالة |
| `ميشكات_جيوميتري_ترياد` | `meshcat.geometry.triad` | دالة |
| `ميشكات_جيوميتري_تريانجولار_ميش_جيوميتري` | `meshcat.geometry.TriangularMeshGeometry` | دالة |
| `ميشكات_جيوميتري_تريانجولار_ميش_جيوميتري_لوير` | `meshcat.geometry.TriangularMeshGeometry.lower` | دالة |
| `ميشكات_جيوميتري_تيكستور` | `meshcat.geometry.Texture` | دالة |
| `ميشكات_جيوميتري_ثريجس_نوع` | `meshcat.geometry.threejs_type` | دالة |
| `ميشكات_جيوميتري_جينيريك_تيكستور` | `meshcat.geometry.GenericTexture` | دالة |
| `ميشكات_جيوميتري_جينيريك_تيكستور_لوير` | `meshcat.geometry.GenericTexture.lower` | دالة |
| `ميشكات_جيوميتري_جينيريك_ماتيريال` | `meshcat.geometry.GenericMaterial` | دالة |
| `ميشكات_جيوميتري_جينيريك_ماتيريال_لوير` | `meshcat.geometry.GenericMaterial.lower` | دالة |
| `ميشكات_جيوميتري_جيوميتري` | `meshcat.geometry.Geometry` | دالة |
| `ميشكات_جيوميتري_جيوميتري_ينترينسيك_ترانسفورم` | `meshcat.geometry.Geometry.intrinsic_transform` | دالة |
| `ميشكات_جيوميتري_داي_ميش_جيوميتري` | `meshcat.geometry.DaeMeshGeometry` | دالة |
| `ميشكات_جيوميتري_داي_ميش_جيوميتري_فروم_تدفق` | `meshcat.geometry.DaeMeshGeometry.from_stream` | دالة |
| `ميشكات_جيوميتري_داي_ميش_جيوميتري_فروم_ملف` | `meshcat.geometry.DaeMeshGeometry.from_file` | دالة |
| `ميشكات_جيوميتري_ريفيرينك_سين_يليمينت` | `meshcat.geometry.ReferenceSceneElement` | دالة |
| `ميشكات_جيوميتري_ريفيرينك_سين_يليمينت_لوير_ين_وبجيكت` | `meshcat.geometry.ReferenceSceneElement.lower_in_object` | دالة |
| `ميشكات_جيوميتري_ستل_ميش_جيوميتري` | `meshcat.geometry.StlMeshGeometry` | دالة |
| `ميشكات_جيوميتري_ستل_ميش_جيوميتري_فروم_تدفق` | `meshcat.geometry.StlMeshGeometry.from_stream` | دالة |
| `ميشكات_جيوميتري_ستل_ميش_جيوميتري_فروم_ملف` | `meshcat.geometry.StlMeshGeometry.from_file` | دالة |
| `ميشكات_جيوميتري_سطر` | `meshcat.geometry.Line` | دالة |
| `ميشكات_جيوميتري_سطر_باسيك_ماتيريال` | `meshcat.geometry.LineBasicMaterial` | دالة |
| `ميشكات_جيوميتري_سطر_سيجمينتس` | `meshcat.geometry.LineSegments` | دالة |
| `ميشكات_جيوميتري_سطر_لوب` | `meshcat.geometry.LineLoop` | دالة |
| `ميشكات_جيوميتري_سفير` | `meshcat.geometry.Sphere` | دالة |
| `ميشكات_جيوميتري_سفير_لوير` | `meshcat.geometry.Sphere.lower` | دالة |
| `ميشكات_جيوميتري_سيليندير` | `meshcat.geometry.Cylinder` | دالة |
| `ميشكات_جيوميتري_سيليندير_لوير` | `meshcat.geometry.Cylinder.lower` | دالة |
| `ميشكات_جيوميتري_سين_يليمينت` | `meshcat.geometry.SceneElement` | دالة |
| `ميشكات_جيوميتري_عنصر_حجم` | `meshcat.geometry.item_size` | دالة |
| `ميشكات_جيوميتري_ماتيريال` | `meshcat.geometry.Material` | دالة |
| `ميشكات_جيوميتري_ميش` | `meshcat.geometry.Mesh` | دالة |
| `ميشكات_جيوميتري_ميش_باسيك_ماتيريال` | `meshcat.geometry.MeshBasicMaterial` | دالة |
| `ميشكات_جيوميتري_ميش_تون_ماتيريال` | `meshcat.geometry.MeshToonMaterial` | دالة |
| `ميشكات_جيوميتري_ميش_جيوميتري` | `meshcat.geometry.MeshGeometry` | دالة |
| `ميشكات_جيوميتري_ميش_جيوميتري_لوير` | `meshcat.geometry.MeshGeometry.lower` | دالة |
| `ميشكات_جيوميتري_ميش_فونج_ماتيريال` | `meshcat.geometry.MeshPhongMaterial` | دالة |
| `ميشكات_جيوميتري_ميش_لامبيرت_ماتيريال` | `meshcat.geometry.MeshLambertMaterial` | دالة |
| `ميشكات_جيوميتري_وبج_ميش_جيوميتري` | `meshcat.geometry.ObjMeshGeometry` | دالة |
| `ميشكات_جيوميتري_وبج_ميش_جيوميتري_فروم_تدفق` | `meshcat.geometry.ObjMeshGeometry.from_stream` | دالة |
| `ميشكات_جيوميتري_وبج_ميش_جيوميتري_فروم_ملف` | `meshcat.geometry.ObjMeshGeometry.from_file` | دالة |
| `ميشكات_جيوميتري_وبجيكت` | `meshcat.geometry.Object` | دالة |
| `ميشكات_جيوميتري_وبجيكت_لوير` | `meshcat.geometry.Object.lower` | دالة |
| `ميشكات_جيوميتري_ورثوجرافيك_كاميرا` | `meshcat.geometry.OrthographicCamera` | دالة |
| `ميشكات_جيوميتري_ورثوجرافيك_كاميرا_لوير` | `meshcat.geometry.OrthographicCamera.lower` | دالة |
| `ميشكات_جيوميتري_يليبسويد` | `meshcat.geometry.Ellipsoid` | دالة |
| `ميشكات_جيوميتري_يليبسويد_ينترينسيك_ترانسفورم` | `meshcat.geometry.Ellipsoid.intrinsic_transform` | دالة |
| `ميشكات_جيوميتري_يماج` | `meshcat.geometry.Image` | دالة |
| `ميشكات_جيوميتري_يماج_تيكستور` | `meshcat.geometry.ImageTexture` | دالة |
| `ميشكات_جيوميتري_يماج_تيكستور_لوير` | `meshcat.geometry.ImageTexture.lower` | دالة |
| `ميشكات_سيرفيرس_تري_تري_نود` | `meshcat.servers.tree.TreeNode` | دالة |
| `ميشكات_سيرفيرس_تري_جد_نود` | `meshcat.servers.tree.find_node` | دالة |
| `ميشكات_سيرفيرس_تري_والك` | `meshcat.servers.tree.walk` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_ZMQ_ويب_سوكيت_بريدج` | `meshcat.servers.zmqserver.ZMQWebSocketBridge` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_ZMQ_ويب_سوكيت_بريدج_انتظار_فور_ويبسوكيتس` | `meshcat.servers.zmqserver.ZMQWebSocketBridge.wait_for_websockets` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_ZMQ_ويب_سوكيت_بريدج_سيتوب_زمق` | `meshcat.servers.zmqserver.ZMQWebSocketBridge.setup_zmq` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_ZMQ_ويب_سوكيت_بريدج_سيند_سين` | `meshcat.servers.zmqserver.ZMQWebSocketBridge.send_scene` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_ZMQ_ويب_سوكيت_بريدج_سيند_يماج` | `meshcat.servers.zmqserver.ZMQWebSocketBridge.send_image` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_ZMQ_ويب_سوكيت_بريدج_شغّل` | `meshcat.servers.zmqserver.ZMQWebSocketBridge.run` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_ZMQ_ويب_سوكيت_بريدج_فوروارد_إلى_ويبسوكيتس` | `meshcat.servers.zmqserver.ZMQWebSocketBridge.forward_to_websockets` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_ZMQ_ويب_سوكيت_بريدج_ماك_اب` | `meshcat.servers.zmqserver.ZMQWebSocketBridge.make_app` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_ZMQ_ويب_سوكيت_بريدج_هاندل_زمق` | `meshcat.servers.zmqserver.ZMQWebSocketBridge.handle_zmq` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_إنشاء_كوماند` | `meshcat.servers.zmqserver.create_command` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_بدء_زمق_سيرفير_اس_سوبروسيس` | `meshcat.servers.zmqserver.start_zmq_server_as_subprocess` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_جد_افيلابل_بورت` | `meshcat.servers.zmqserver.find_available_port` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_ستاتيك_ملف_هاندلير_نو_ذاكرة_مؤقتة` | `meshcat.servers.zmqserver.StaticFileHandlerNoCache` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_ستاتيك_ملف_هاندلير_نو_ذاكرة_مؤقتة_ضبط_يكسترا_هيديرس` | `meshcat.servers.zmqserver.StaticFileHandlerNoCache.set_extra_headers` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_طابق_زمق_ورل` | `meshcat.servers.zmqserver.match_zmq_url` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_طابق_ويب_ورل` | `meshcat.servers.zmqserver.match_web_url` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_كابتور` | `meshcat.servers.zmqserver.capture` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_مين` | `meshcat.servers.zmqserver.main` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_ويب_سوكيت_هاندلير` | `meshcat.servers.zmqserver.WebSocketHandler` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_ويب_سوكيت_هاندلير_افتح` | `meshcat.servers.zmqserver.WebSocketHandler.open` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_ويب_سوكيت_هاندلير_عند_أغلق` | `meshcat.servers.zmqserver.WebSocketHandler.on_close` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_ويب_سوكيت_هاندلير_عند_ميساج` | `meshcat.servers.zmqserver.WebSocketHandler.on_message` | دالة |
| `ميشكات_فيسواليزير_سركدوك_يسكاب` | `meshcat.visualizer.srcdoc_escape` | دالة |
| `ميشكات_فيسواليزير_فيسواليزير` | `meshcat.visualizer.Visualizer` | دالة |
| `ميشكات_فيسواليزير_فيسواليزير_أغلق` | `meshcat.visualizer.Visualizer.close` | دالة |
| `ميشكات_فيسواليزير_فيسواليزير_احذف` | `meshcat.visualizer.Visualizer.delete` | دالة |
| `ميشكات_فيسواليزير_فيسواليزير_افتح` | `meshcat.visualizer.Visualizer.open` | دالة |
| `ميشكات_فيسواليزير_فيسواليزير_انتظار` | `meshcat.visualizer.Visualizer.wait` | دالة |
| `ميشكات_فيسواليزير_فيسواليزير_جلب_يماج` | `meshcat.visualizer.Visualizer.get_image` | دالة |
| `ميشكات_فيسواليزير_فيسواليزير_جوبيتير_سيل` | `meshcat.visualizer.Visualizer.jupyter_cell` | دالة |
| `ميشكات_فيسواليزير_فيسواليزير_ريندير_ستاتيك` | `meshcat.visualizer.Visualizer.render_static` | دالة |
| `ميشكات_فيسواليزير_فيسواليزير_ستاتيك_هتمل` | `meshcat.visualizer.Visualizer.static_html` | دالة |
| `ميشكات_فيسواليزير_فيسواليزير_ضبط_انيماتيون` | `meshcat.visualizer.Visualizer.set_animation` | دالة |
| `ميشكات_فيسواليزير_فيسواليزير_ضبط_بروبيرتي` | `meshcat.visualizer.Visualizer.set_property` | دالة |
| `ميشكات_فيسواليزير_فيسواليزير_ضبط_ترانسفورم` | `meshcat.visualizer.Visualizer.set_transform` | دالة |
| `ميشكات_فيسواليزير_فيسواليزير_ضبط_وبجيكت` | `meshcat.visualizer.Visualizer.set_object` | دالة |
| `ميشكات_فيسواليزير_فيسواليزير_عرض_ينتو` | `meshcat.visualizer.Visualizer.view_into` | دالة |
| `ميشكات_فيسواليزير_فيسواليزير_ورل` | `meshcat.visualizer.Visualizer.url` | دالة |
| `ميشكات_فيسواليزير_فيوير_نافذة` | `meshcat.visualizer.ViewerWindow` | دالة |
| `ميشكات_فيسواليزير_فيوير_نافذة_افتح` | `meshcat.visualizer.ViewerWindow.open` | دالة |
| `ميشكات_فيسواليزير_فيوير_نافذة_انتظار` | `meshcat.visualizer.ViewerWindow.wait` | دالة |
| `ميشكات_فيسواليزير_فيوير_نافذة_جلب_سين` | `meshcat.visualizer.ViewerWindow.get_scene` | دالة |
| `ميشكات_فيسواليزير_فيوير_نافذة_جلب_يماج` | `meshcat.visualizer.ViewerWindow.get_image` | دالة |
| `ميشكات_فيسواليزير_فيوير_نافذة_ريكويست_ويب_ورل` | `meshcat.visualizer.ViewerWindow.request_web_url` | دالة |
| `ميشكات_فيسواليزير_فيوير_نافذة_سيند` | `meshcat.visualizer.ViewerWindow.send` | دالة |
| `ميشكات_فيسواليزير_فيوير_نافذة_كونيكت_زمق` | `meshcat.visualizer.ViewerWindow.connect_zmq` | دالة |
| `ميشكات_فيوير_اسيتس_مسار` | `meshcat.viewer_assets_path` | دالة |
| `ميشكات_كوماندس_احذف` | `meshcat.commands.Delete` | دالة |
| `ميشكات_كوماندس_احذف_لوير` | `meshcat.commands.Delete.lower` | دالة |
| `ميشكات_كوماندس_ضبط_انيماتيون` | `meshcat.commands.SetAnimation` | دالة |
| `ميشكات_كوماندس_ضبط_انيماتيون_لوير` | `meshcat.commands.SetAnimation.lower` | دالة |
| `ميشكات_كوماندس_ضبط_بروبيرتي` | `meshcat.commands.SetProperty` | دالة |
| `ميشكات_كوماندس_ضبط_بروبيرتي_لوير` | `meshcat.commands.SetProperty.lower` | دالة |
| `ميشكات_كوماندس_ضبط_ترانسفورم` | `meshcat.commands.SetTransform` | دالة |
| `ميشكات_كوماندس_ضبط_ترانسفورم_لوير` | `meshcat.commands.SetTransform.lower` | دالة |
| `ميشكات_كوماندس_ضبط_وبجيكت` | `meshcat.commands.SetObject` | دالة |
| `ميشكات_كوماندس_ضبط_وبجيكت_لوير` | `meshcat.commands.SetObject.lower` | دالة |
| `ميشكات_كوماندس_كابتور_يماج` | `meshcat.commands.CaptureImage` | دالة |
| `ميشكات_كوماندس_كابتور_يماج_لوير` | `meshcat.commands.CaptureImage.lower` | دالة |
| `ميشكات_مسار_مسار` | `meshcat.path.Path` | دالة |
| `ميشكات_مسار_مسار_ألحق` | `meshcat.path.Path.append` | دالة |
| `ميشكات_مسار_مسار_لوير` | `meshcat.path.Path.lower` | دالة |
| `ميشكات_سيرفيرس_زمقسيرفير_MAX_محاولات` | `meshcat.servers.zmqserver.MAX_ATTEMPTS` | ثابت |
| `ميشكات_سيرفيرس_زمقسيرفير_افتراضي_ZMQ_PORT` | `meshcat.servers.zmqserver.DEFAULT_ZMQ_PORT` | ثابت |
| `ميشكات_سيرفيرس_زمقسيرفير_افتراضي_ZMQ_ميثود` | `meshcat.servers.zmqserver.DEFAULT_ZMQ_METHOD` | ثابت |
| `ميشكات_سيرفيرس_زمقسيرفير_افتراضي_فيليسيرفير_PORT` | `meshcat.servers.zmqserver.DEFAULT_FILESERVER_PORT` | ثابت |
| `ميشكات_سيرفيرس_زمقسيرفير_فيوير_HTML` | `meshcat.servers.zmqserver.VIEWER_HTML` | ثابت |
| `ميشكات_سيرفيرس_زمقسيرفير_فيوير_ROOT` | `meshcat.servers.zmqserver.VIEWER_ROOT` | ثابت |
