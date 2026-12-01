# Open Source Contribution Report — 2026-12-01

Gian Sandoval — @GianSandoval5. Fecha de análisis: 1 de diciembre de 2026, America/Lima.

## Resumen ejecutivo

Se recuperó el registro original Open_Source_Contribution_Tracker_Gian_Sandoval.md, ID libfile_1be2a98468448191867ea50576afcaed, versión 12, 1 133 177 bytes, modificado el 30/11 a las 13:09:57Z. Se leyó el informe anterior del 30/11 y el tramo más reciente del registro. No se afirma haber leído hoy de nuevo sus 20 508 líneas. La conexión autenticada corresponde a GianSandoval5, id 107137866. Se revisaron primero los siete PR propios, sus heads, comentarios, reviews y checks, y las ramas de cinco forks.

La prioridad técnica fue continuar la validación de Windows del borrador NavigationRail ya implementado, sin comenzar otra corrección. Se creó únicamente instrumentación de CI en el fork propio. La implementación funcional y los siete PR anteriores mantienen sus heads. No hubo observaciones humanas nuevas.

| Métrica de esta iteración | Conteo real |
|---|---:|
| Repositorios prioritarios legibles y consultados | 6/6 |
| Issues únicos catalogados por búsqueda selectiva | 26 |
| Issues únicos consultados, incluido seguimiento | 30 |
| Lecturas individuales de issues | 10 |
| Nuevos análisis completos / provisional previa reconsiderada | 6 / 1 |
| Nuevas oportunidades disponibles confirmadas | 0 |
| Faltantes para cinco nuevas oportunidades confirmadas | 5 |
| Candidatas provisionales | 4 |
| Nuevos descartes o reservas | 3 |
| Problemas nuevos distintos reproducidos | 0 |
| Problema anterior reproducido en otra plataforma | 1: NavigationRail en Windows |
| Nuevas correcciones funcionales / nuevos PR | 0 / 0 |
| PR propios anteriores revisados | 7: seis draft y uno no draft |
| PR marcados Ready hoy / merges / aceptaciones | 0 / 0 / 0 |

**Resultado recomendado:** continuar Flutter #197514 / packages draft #13819. El nuevo resultado de Windows distingue regresiones funcionales de validación de metadatos. No se presenta el job completo como exitoso.

### Verificación de Windows ejecutada hoy

[Run de regresiones46649365947](https://github.com/GianSandoval5/packages/actions/runs/46649365947), job142649077547, headCI f73d130b643259816df4636abe5d33fb3015bdf7, WindowsServer2022/Flutter3.50.1/Dart3.14.0:

| Comando / comprobación | Exit code y resultado |
|---|---|
| flutter --version --machine | 0; SDK oficial fijado por SHA |
| flutter pub get, en material_ui | 0 |
| dart pub get, en script/tool | 0 |
| flutter test --no-pub --reporter json test/navigation_rail_test.dart --plain-name "NavigationRail distributes destinations", restaurando solo source base | 1 esperado;3pass/3fail/0skip; exactamente spaceBetween/spaceAround/spaceEvenly |
| flutter test --no-pub --reporter json test/navigation_rail_test.dart test/navigation_rail_theme_test.dart, source parcheado | 0;121pass/0fail/0skip |
| flutter_plugin_tools format --packages material_ui --base-sha BASE --no-clang-format --no-java --no-kotlin | 0; solo Dart afectado |
| flutter_plugin_tools analyze --packages material_ui --base-sha BASE | 0; análisis de paquete/example con fatal infos |
| flutter_plugin_tools validate --packages material_ui --check-for-missing-changes --base-sha BASE | 1; Missing version change |
| flutter_plugin_tools license-check --packages material_ui --base-sha BASE | 1; licencias no reconocidas en terceros |
| publish-check y source-clean en este run | No alcanzados por el assert de license-check; se ejecutan en el seguimiento de abajo |

En los comandos flutter_plugin_tools, el prefijo completo es dart run script/tool/bin/flutter_plugin_tools.dart y BASE=6944234080980b32f2c12afb98b693d3a55a01e7. No se eliminaron aserciones de los tests ni se sustituyeron fallos por excepciones de validación.

El diagnóstico guardado confirma que existe el pending changelog y que su ruta nativa D:\\a\\packages\\packages\\packages\\material_ui\\pending_changelogs\\fix_navigation_rail_main_axis_alignment.yaml no se divide por '/': el resultado sigue siendo la ruta completa, en vez del basename. Esto respalda el mecanismo del fallo del validador. El license checker también compara file.path con '/third_party/packages/<dir>/' (línea244), lo que explica potencialmente que no reconozca las licencias a nivel de directorio en Windows.

[Seguimiento46650127556](https://github.com/GianSandoval5/packages/actions/runs/46650127556), job142651754599, headCI1e01dbdf4e60da8980cc1d1a01eb10bd0df1ab53, completado con estado failure deliberadamente conservado:

| Comprobación pendiente / contraste | Resultado |
|---|---|
| version, pub-get, tool-setup | 0 cada uno |
| license-check sobre parche | 1 |
| publish-check del paquete, simulación | 0; no se publicó paquete |
| git diff --exit-code -- packages script | 0; fuentes restauradas sin cambios locales |
| git diff 66f894... HEAD -- packages script | 128, bad object: checkout superficial no tenía el objeto66f; no se afirma éxito de este comando |
| git worktree add --detach de BASE | 0 |
| dart pub get en tool de BASE | 0 |
| license-check sobre BASE intacta | 1; exactamente los mismos50 archivos third_party que el parche |

Se resolvió la duda de identidad por otra evidencia de solo lectura, sin repetir suites: los árboles Git obtenidos de la API para el commit funcional66f y el headCI1e01 contienen exactamente los mismos subárboles packages=f58404b12527fadd9f2ddb8ff23548bd5dafafa6, script=335237a528acb04180f274ae62d75ae051a2a4f5 y third_party=9de9c8d91246c15135700483ed49ad4fd7dca8c7. Las respuestas no estaban truncadas. Esto no convierte el comando git fallido en aprobado.

El fallo de licencias es reproducible en la base, ajeno a la corrección funcional; la comparación de rutas no exime ni rebaja el check. El código de license_check_command.dart usa un prefijo con '/' para directorios que toman su licencia del LICENSE del paquete, coherente con el fallo nativo Windows observado. No se corrigieron herramientas del repositorio ni se abrieron propuestas paralelas.

Artefacto del seguimiento: [15489747793](https://github.com/GianSandoval5/packages/actions/runs/46650127556/artifacts/15489747793),96 739bytes; SHA256 publicado por Actions a2ace08ad7aa7b1419bb6ce293a0bdac44764d4e5bb99642cae249ec83f52d7e.

Artefacto del run de regresiones: [15488488759](https://github.com/GianSandoval5/packages/actions/runs/46649365947/artifacts/15488488759),59 224bytes; SHA256 publicado por Actions bc713fe3822a03d8278086a24c4d1d0eb84ed1fbeccccc25c65ac004389ac95c. Se preserva también el primer intento46648015581, detenido en validate, artefacto15488816863, SHA256 f7330fbf2a030d733adedf492710a2ef30fb56240101e463fec3b3324b103c02.

La validación Linux del30/11 permanece documentada: [run46424490539](https://github.com/GianSandoval5/packages/actions/runs/46424490539),121pass y todos los checks anteriores0. No se repitió ni se presenta como ejecutada hoy. No se hizo inspección visual de app Windows, prueba física, web/VoiceOver ni builds Android/iOS. **Windows confirma regresión y corrección funcional; los gates de herramientas fallidos se conservan explícitamente.**

## Continuidad, identidad y cobertura

La URL solicitada facebook/react-native vuelve a resolver canónicamente a react/react-native mediante la respuesta del repositorio. Se consultaron flutter/flutter, firebase/flutterfire, react/react-native, firebase/firebase-js-sdk, firebase/firebase-android-sdk y firebase/firebase-ios-sdk. flutter/packages se usa justificadamente para los paquetes a los que pertenecen los issues de Flutter.

Se hizo una búsqueda por repositorio, escalonada, de issues abiertos actualizados desde 2026-11-30, con un máximo de cinco resultados recientes por repo; sin filtros que supongan etiquetas genéricas inexistentes. Se conservaron las etiquetas reales de los issues seleccionados. No hubo 429 ni Retry-After observado. Es un barrido selectivo y no exhaustivo: no se revisó la totalidad de issues abiertos ni todas las etiquetas de los seis repositorios.

| Repositorio | Issues catalogados |
|---|---|
| flutter/flutter | 197700, 188386, 175519, 197698, 91715 |
| firebase/flutterfire | 18224, 18324, 19021 |
| react/react-native | 60301, 45925, 55530, 60419, 59694 |
| firebase/firebase-js-sdk | 5371, 10691, 10696, 10697, 10698 |
| firebase/firebase-android-sdk | 6857, 6891, 7421, 8875, 3908 |
| firebase/firebase-ios-sdk | 17162, 17136, 17157 |

Los otros cuatro issues consultados individualmente son Firebase JS10641 y Flutter197031/197542/197514. Los catálogos automáticos/nightly, las entradas ya descartadas y los resultados sin lectura completa no se promueven a oportunidades verificadas. Se conservan los gates previos de 10696/10697, FlutterFire19021, Android8875 e iOS17136; una actualización de fecha por sí sola no reabre un descarte.

Para los seis nuevos análisis y AX197542 se leyeron descripción, comentarios y timeline, además de búsquedas all-state de PR por número y palabras clave. Para go_router se buscó también en flutter/packages. Las coincidencias de números ajenas al problema se distinguieron de soluciones. No se usó solo -linked:pr.

La rama original de Firebase JS10641 continúa archivada: el issue sigue abierto, updated_at 2026-11-23T20:57:52Z, pero el PR ajeno10649 sigue abierto y sin merge, head 0b84028005e8f33ec82c72f18f9c8d1d0d94ecea. No se restaura el parche para competir. La aprobación del17/11 se conserva exclusivamente para esa contribución y no se extrapola a otros PR. Flutter197031 sigue asignado a bkonyi, sin novedad que justifique repetir su análisis.

## Nuevas candidatas: cuatro provisionales, ninguna vacante confirmada

Las estimaciones siguientes excluyen la espera de revisión. Las probabilidades son juicios de ingeniería condicionales, no estadísticas ni garantías de aceptación. Ninguno de estos cuatro problemas se reprodujo por Gian en esta iteración.

### Flutter197698 — Avoid Project-object dependency notation in Flutter's Android Gradle plugin

[Issue](https://github.com/flutter/flutter/issues/197698). Abierto, updated_at 2026-12-01T11:36:57Z, sin etiquetas, asignación ni comentarios observados.

Problema reportado: Gradle9.6 advierte sobre notación de dependencias basada en objetos Project, prevista como incompatible con Gradle10. El autor reporta Flutter3.47.8 (737ba8f885) y estable3.50.1 y una corrección local propia; no se ejecutó su reproducción.

Causa apoyada por código: en Flutter main 5a1b24f9ad935817a3b474dfe3cde9ba2159ea7e, packages/flutter_tools/gradle/src/main/kotlin/plugins/PluginHandler.kt, líneas116 y262, se pasa pluginProject/dependencyProject a dependencies.add. La advertencia en Gradle9.6 y la equivalencia de alternativas siguen sin comprobarse en nuestro entorno.

Propuesta tentativa: construir ProjectDependency por ruta usando una API compatible con el mínimo Gradle soportado y mantener configuraciones y resolución entre proyectos. No subir el mínimo Gradle por conveniencia. PluginHandler.kt está inspeccionado; la ubicación concreta de tests de PluginHandler es tentativa. Probar matriz del mínimo Gradle soportado por la rama (aún por comprobar) y9.6, configuración, build y ausencia de advertencia.

Severidad media, impacto futuro en compilaciones Android; dificultad2/5; desarrollo2–4h más matriz; aceptación45–60%, condicionada a compatibilidad y disponibilidad. **Provisional:** el autor ya tiene trabajo local y no hay confirmación de que necesite otra implementación. Búsqueda all-state por197698 y términos de notación no identificó PR exacto; no equivale a disponibilidad garantizada.

### React Native60419 — meta-import-risk.yml fails with Cannot find module on old base.sha

[Issue](https://github.com/react/react-native/issues/60419). Abierto, updated_at 2026-12-01T00:47:09Z; etiqueta real Needs: Triage :mag:, sin asignación ni comentarios.

Reportado main19c49e354f/Node26.13.1; el autor proporciona un reproducer externo y logs que no se ejecutaron ni se inspeccionaron como repositorio separado. Las cifras de PR afectados son del autor y no se presentan como medición propia.

Código inspeccionado en main2de6e309f917850652b8396bcf2153977ded25b7: .github/workflows/meta-import-risk.yml usa github.event.pull_request.base.sha en tres checkouts, mientras la revisión actual requiere módulos incorporados en60330/60397. Esto respalda la incompatibilidad de revisiones; no reproduce una ejecución propia del workflow.

Propuesta tentativa: alinear código y scripts de una revisión confiable coherente con pull_request_target. Necesita contrato y revisión del mantenedor porque maneja contexto privilegiado. No usar código no confiable del PR con secretos ni ampliar permisos. Pruebas: base anterior a60330 y base actual, módulos y clasificación, ejecución Actions con permisos mínimos.

All-state por60419 y base.sha no encontró fix exacto. Se leyó60313, merged, head ca9a384b6341531898c8dd76d0f86641cbf06fe0, que resuelve permisos de etiquetado y no este error de módulos. No se recicla su cambio de permisos.

Severidad media de CI; dificultad3/5;3–6h más Actions/revisión; aceptación40–60% condicional. **Provisional:** requiere acordar diseño y verificar reproducción; no se modifica un workflow privilegiado basándose solo en el reporte.

### Flutter175519 — [go_router] relative navigation leads to error if user navigates quickly

[Issue](https://github.com/flutter/flutter/issues/175519). Abierto, updated_at 2026-12-01T11:45:55Z; package, team-ecosystem, has reproducible steps, P2, p: go_router, p: go_router_builder, triaged-ecosystem y found in release:3.35/3.37. Sin asignación.

Reportado go_router16.2.1, builder4.0.1, Dart3.9.2, Pixel7 Android. Triager reprodujo históricamente Flutter3.35.3/3.37dev; el nuevo comentario7310105260 es confirmación del síntoma, sin nueva reproducción actual. Dos navegaciones B.go/C.goRelative en el mismo frame terminan en /a/b/c frente a /a/c esperado por el autor.

En packages main0fe5aeb7f8919d5ba4a9eb47a25965c8ba516611 se inspeccionaron information_provider.dart y route_data.dart. _setValue concatena URI relativa contra _value.uri y actualiza _value inmediatamente: consistente con el reporte, sin reproducción propia ni contrato de API resuelto.

Propuesta tentativa: resolver navegación relativa con la base contextual acordada y una regresión de dos intenciones del mismo frame, además de push/pop y serialización habituales. No aplicar un debounce que descarte navegaciones globalmente. All-state en Flutter/packages no encontró PR por175519; paquetes12438 y11726 se leyeron y están cerrados sin merge para un caso distinto182441. No son solución fusionada ni propuestas a repetir automáticamente.

Severidad media de navegación; dificultad3/5;4–8h; aceptación35–55% condicional a confirmar contrato y versión actual. **Provisional:** faltan reproducción en SDK actual y acuerdo sobre semántica.

### Flutter197542 — macOS AXIncrement/AXDecrement no actúan sobre Slider

[Issue](https://github.com/flutter/flutter/issues/197542). Abierto, updated_at 2026-11-30T18:19:18Z; engine, a: accessibility, platform-macos, a: desktop, fyi-macos, team-accessibility, found in release:3.50. Sin asignación.

**Novedad relevante:** comentario7287674609 del mantenedor invita a un PR con pruebas y deriva a accessibility. La invitación se dirige al autor del reporte, que ya ofrecía implementar; no concede a Gian exclusividad ni confirma disponibilidad.

Reportado Flutter3.50.1/macOS/Accessibility Inspector. No se verificó VoiceOver ni macOS por nuestra parte. Código main5a1b... flutter_platform_node_delegate.cc inspeccionado: AccessibilityPerformAction mapea default/focus/scroll, sin casos incremento/decremento. Causa de despacho respaldada por código, sin prueba AX nativa propia.

Propuesta tentativa: mapear kIncrement/kDecrement a acciones semánticas compatibles, con pruebas de Slider, acciones no soportadas y puente macOS real. Archivo de implementación inspeccionado; ubicación de pruebas unitarias del delegate tentativa. All-state por197542 y AXIncrement/AXDecrement sin PR exacto observado.

Severidad media de accesibilidad; dificultad2/5;4–8h; aceptación55–70% condicional, mejorada por interés explícito del mantenedor pero dependiente de pruebas nativas y coordinación. **Provisional:** no iniciar otra corrección mientras sigue pendiente Windows13819 ni duplicar la oferta del autor.

## Descartes y condiciones para reabrir

| Issue | Evidencia observada el1/12 | Decisión y gate |
|---|---|---|
| [Firebase JS10691](https://github.com/firebase/firebase-js-sdk/issues/10691) | Auth/needs-attention; updated_at2026-12-01T06:41:41Z; asignado hsubox76. PR10707 abierto, head8e76d3414d6b63e44e678e657d94324b9e083f78, aborda restauración de sesión tras sign-out con IndexedDB ocupado. SDK13.4/auth1.13.1, Linuxaarch64/Chromium156 reportados;32 corridas del autor, no nuestras. | Solución activa: descartar duplicación. Reabrir solo si10707 cierra sin resolver o surge un subcaso independiente. |
| [Firebase JS10698](https://github.com/firebase/firebase-js-sdk/issues/10698) | Firestore; updated_at2026-11-30T17:39:33Z; asignado cherylEnkidu por evento37730259945. SDK13.4/firestore4.20, macOS26/Chromium1194/Node24.11.1/Java25/emulador15.37 reportados. No PR exacto por número/limbo/readTime/secondary;2374 es coincidencia ajena. | Reservado por asignación, no se afirma que haya código en curso. Reabrir si se libera o se identifica tarea residual independiente. No reproducido por nosotros. |
| [Firebase iOS17157](https://github.com/firebase/firebase-ios-sdk/issues/17157) | functions/needs-info; updated_at2026-11-30T09:42:00Z. SDK13.2 vs12.18, Xcode26.6; iOS exacto ausente. Comentario7263113883 pide aislar tokens/URLSession, deadline>70s, trazas, Auth/AppCheck y dependencias. Package.resolved vacío. | Falta reproducción suficiente y capa causal. Reabrir con app mínima y evidencia diagnóstica solicitada. No introducir timeout/reset de sesión especulativos. |

## Cartera anterior: cinco trabajos ya preparados, no cinco vacantes nuevas

Los datos de implementación y validación que siguen proceden del informe30/11 y sus evidencias históricas; hoy se refrescaron PR/heads/reviews/checks. No se afirma revalidación de los cuatro trabajos ajenos al objetivo NavigationRail.

1. **[Flutter197514 — NavigationRail mainAxisAlignment](https://github.com/flutter/flutter/issues/197514)**, [draft13819](https://github.com/flutter/packages/pull/13819). Actualizado el30/11T11:49:51Z; etiquetas p: material_ui/package/team-design, sin asignación y tres comentarios. Causa verificada: columna semántica compacta agrupa todos los destinos, por lo que la columna exterior reparte un único grupo. Implementación: dar espacio restante al grupo y alinear sus destinos cuando el rail no desplazable recibe mainAxisAlignment explícito. Conserva semántica tabBar/tab. Archivos inspeccionados/modificados: packages/material_ui/lib/src/navigation_rail.dart, test/navigation_rail_test.dart y pending_changelogs/fix_navigation_rail_main_axis_alignment.yaml. Seis regresiones geométricas y una semántica. Reportado Windows/Flutter3.47.5 y confirmado por autor3.50.1; versión instalada exacta del paquete no indicada. Verificado material_ui1.11.1/Flutter3.50.1/Dart3.14 en Linux30/11 y alcance Windows detallado arriba. Severidad media; dificultad3/5; desarrollo original3–6h; aceptación55–70% condicional a diseño, semántica y CI upstream. **Recomendación concreta: terminar este trabajo y su validación antes de otra corrección.**

2. **[Firebase JS10683 — launcher Firestore ignora --platform browser](https://github.com/firebase/firebase-js-sdk/issues/10683)**, [draft10689](https://github.com/firebase/firebase-js-sdk/pull/10689). Causa verificada históricamente: --project=node fijo. Selección browser preservando TEST_PLATFORM, Lite, flags/debug y filtros; módulos run-tests TS/JS, test CJS, fixture y package.json. Reportado macOS/Node sin versión exacta; verificado28/11 Ubuntu22.04/Node24.22.3/Yarn1.22.22/Chromium156/base6e8b0eb9e64365fb7c4b44359949a83f865c41c4. Baseline5fallos/5pass; parche10 CLI+11Node+11browser, lint/tipos/formato/generador limpios. CI46146210300. Impacto medio en infraestructura de tests; dificultad2/5;2–4h; aceptación55–70% condicionada a contrato del launcher. Implementado/validado en ese alcance/publicado draft, no aceptado.

3. **[Firebase JS10662 — error permanente con write pipeline vacío](https://github.com/firebase/firebase-js-sdk/issues/10662)**, [draft10680](https://github.com/firebase/firebase-js-sdk/pull/10680). Causa verificada: shift sobre pipeline vacío seguido de batchId inutiliza AsyncQueue. Guarda de longitud manteniendo backoff/escrituras; remote_store.ts, spec_builder.ts, spec_test_runner.ts, write_spec.test.ts y changeset. Reportado Firebase12.18/firestore4.17.1 y13.4/4.20/macOS/Chromium. Verificado25/11 base6e8b0eb, Node24.22.3 y Vitest browser/Chromium156 con transporte mock: baseline4fallos, parche332pass/60omisiones preexistentes. Sin backend real ni móvil. Impacto alto; dificultad2/5;3–6h; aceptación65–80% condicional. Implementado/validado/publicado draft, no aceptado.

4. **[Flutter197109 — local_auth_windows /await y C++20](https://github.com/flutter/flutter/issues/197109)**, [draftpackages13793](https://github.com/flutter/packages/pull/13793). Causa verificada: /await incompatible con C++20, PPL sin uso y return en coroutine; retirar /await/PPL y co_return. Archivos windows/CMakeLists.txt, local_auth.h, local_auth_plugin.cpp, pubspec y CHANGELOG; base5b93485. Reportado local_auth3.0.2/windows2.0.2, Flutter3.50.0/1 yVS18.12.1. Verificado24/11 Flutter3.50.1/Dart3.14, VS2022 17.14.45 yVS2026 18.12.0, WindowsServer2022/2025 Debugx64: baselineSTL1011, parche compila con7nativas+15Dart por runner. Sin Windows Hello interactivo/Release/ARM64. Impacto alto de compilación; dificultad2/5;2–4h; aceptación60–75% condicional. Implementado/validado/publicado draft, no aceptado.

5. **[React Native60281 — Fantom nested Text string frente a array](https://github.com/react/react-native/issues/60281)**, [draft60315](https://github.com/react/react-native/pull/60315). Causa verificada: emisor C++ incumple contrato Flow. Emite folly::dynamic::array(fragment.string), con expectativas JSON/objeto/JSX. Archivos private/react-native-fantom/tester/src/render/RenderOutput.cpp y src/__tests__/Fantom-itest.js. Reportado RNmainc4b72b4/0.88/Linux/Clang23.1.3. Verificado26/11 basedce80ca, Node22.14/Yarn1.22.22/Clang14/HermesFabric: baseline41pass/2fallos/4pending; parche204pass/4pending, lint/formato/Flow0. No compilación app Android/iOS ni suite completa. Impacto medio; dificultad2/5;4–8h; aceptación55–70% condicional a MetaCLA y contrato. Implementado/validado/publicado draft, no aceptado.

## Siete contribuciones anteriores: estado refrescado

| PR | Head observado | Estado y gates |
|---|---|---|
| [packages13819](https://github.com/flutter/packages/pull/13819) | 66f894bb118d7202cecfe240ae0e3efe1646c6c5 | Draft/open/unmerged. Sin reviews/comentarios. CLA y check-changes success; cuatro zizmor skipped; Awaiting CICD label queued. Windows nuevo no altera este head. |
| [Firebase JS10689](https://github.com/firebase/firebase-js-sdk/pull/10689) | ce5004a7590cf3db581c003e8a7a92af8c13324a | Draft/open/unmerged. CLA/cinco Wiz success; SAST0. Review Gemini6088350867 COMMENTED, inline4719553127 ya atendida históricamente; sin petición humana nueva. |
| [Firebase JS10680](https://github.com/firebase/firebase-js-sdk/pull/10680) | 010d718af38fc23720a1e56a3779e8a787a017ee | Draft/open/unmerged. CLA/cinco Wiz success; review Gemini6074289144 sin nueva petición. |
| [packages13793](https://github.com/flutter/packages/pull/13793) | 0eb71fa821318e3188e0db8ac7d715ff5faf9888 | Draft/open/unmerged. Sin comentarios/reviews; CLA/check-changes/cuatro zizmor success; Awaiting CICD label queued. |
| [RN60315](https://github.com/react/react-native/pull/60315) | b65bd261e9190bf2ef504e7d6d9457453bad245d | Draft/open/unmerged. MetaCLA action_required y label/classify failure históricos; cuatro checks success. Sin feedback humano nuevo. No se firma acuerdo ni se fuerza rerun sin motivo. |
| [Firebase JS10656](https://github.com/firebase/firebase-js-sdk/pull/10656) | cd799625f50a051f4744ac9de795ea8265a9288b | Open/unmerged, no draft desde antes de hoy. Cinco Wiz success, fallo CLA histórico; review automática sin cambios solicitados. No se promovió hoy ni se presume aceptado. |
| [Flutter197167](https://github.com/flutter/flutter/pull/197167) | 9ac25d033280c7ee6aad816df21b13be0f9e34af | Draft/open/unmerged. Sin comentarios/reviews; CLA/check-changes success; cuatro zizmor skipped; Awaiting CICD label queued. |

## Trabajo técnico y reglas del proyecto

Base funcional upstream6944234080980b32f2c12afb98b693d3a55a01e7, rama fix/material-ui-navigation-rail-alignment-197514, head66f894bb118d7202cecfe240ae0e3efe1646c6c5. Tres archivos,140adiciones/43eliminaciones, un commit consolidado. No se modificó hoy. El diff revisable sigue en https://github.com/flutter/packages/pull/13819/files.

Se releyeron AGENTS raíz, CONTRIBUTING, LICENSE y ci_config.yaml de la base. Se conservaron las instrucciones y lecturas documentales completas del30/11: README del paquete, plantilla PR, contribución/estilo/tree hygiene y política de IA. CODE_OF_CONDUCT y SECURITY heredados de flutter/.github, revisión d90760ad15588d13a64890b5d33b6ed3086090b8, se releyeron hoy. Licencia BSD3-clause preservada. GoogleCLA obligatorio y check success observado para13819; no se firmó acuerdo. No DCO exigido en documentos inspeccionados. El ci_config específico usa release:batch:true: el pending changelog es la política aplicable, sin bump directo por conveniencia.

Rama de CI propia creada hoy: ci/verify-material-ui-windows-197514. Commit27afc344fd7b5dc72f690813f2d8481207745886, “ci: verify NavigationRail regressions on Windows”. Commit de instrumentación posterior f73d130b643259816df4636abe5d33fb3015bdf7, “ci: collect independent Windows checks and regression counts”. Un tercer commit, 1e01dbdf4e60da8980cc1d1a01eb10bd0df1ab53, “ci: compare Windows license baseline and collect remaining checks”, aísla las comprobaciones pendientes sin repetir las suites ya aprobadas. Solo workflow/verificadores de fork; sin PR ni cambio funcional adicional.

Archivos de instrumentación:
- .github/workflows/verify-material-ui-windows-197514.yml
- verification/verify_material_ui_windows_197514.py
- verification/verify_material_ui_windows_followup_197514.py

Runner windows-2022, timeout30min, contents:read, checkout/upload-artifact fijados por SHA, persist-credentials:false, sin añadir secretos. Flutter3.50.1 se clona del repo oficial y se verifica SHA ae9b586f34a8443573f82ef57c3bf914a908cbf7. Se obtiene explícitamente la base funcional. Solo dependencias necesarias de material_ui y script/tool. El harness restaura siempre el archivo original en finally y exige exactamente los tres nombres de fallo esperados.

Diagnóstico del validador: script/tool/lib/src/validators/version_and_changelog_validator.dart en la base compara rutas Git con entry.file.path.split('/').last. En Windows, un path nativo con barras inversas no produce el basename esperado. La observación de ejecución y el archivo de diagnóstico delimitan esta inferencia; no se ha corregido ese tool, escrito otro PR, añadido labels override ni declarado validación completa.

Los logs y results.json quedan en artefactos de los runs vinculados. No se descargó ni volvió a calcular hoy el hash de esos ZIP: los SHA256 citados para Windows son los publicados por actions/upload-artifact. El Linux histórico sí cuenta con hash documentado en el informe anterior. El informe no equivale a certificación Android/iOS.

## Entrega, persistencia y siguiente acción

No hay equipo asociado a esta ejecución y no está expuesta una operación para asociarlo. Por eso no se usó terminal, no se inventaron paths, no se ejecutaron comandos locales ni se pudo materializar y reemplazar el registro original. Su identidad e historial se conservan **sin cambios en versión12**. La limitación es de escritura del archivo, no de conexión GitHub.

Como entrega alternativa, este informe, metadatos y Pending_Tracker_Update_2026-12-01.md se conservan en una rama de documentación del fork propio. El anexo es una actualización pendiente para el mismo ID original, no un nuevo tracker ni una sustitución del historial. Debe incorporarse usando el guard de versión12, tras comprobar que nadie lo actualizó entretanto. No se copia el registro privado completo al repositorio público. El commit de documentación no se cuenta como contribución funcional.

El suplemento inglés de descripción de PR está preparado como archivo, pero **no fue publicado en13819**. Los borradores se mantienen como tales. No se publicaron comentarios en issues, menciones, Ready, merges ni cambios en ramas oficiales/protegidas.

Siguiente acción concreta: resolver o delimitar los fallos de metadatos/licencias de las herramientas en Windows, conservar los resultados funcionales y completar la revisión personal del diff13819 y checklist antes de solicitar autorización específica para Ready. La invitación de AX197542 queda registrada como provisional para después, respetando el trabajo ofrecido por el autor. La aprobación antigua de10641 no habilita Ready13819.
