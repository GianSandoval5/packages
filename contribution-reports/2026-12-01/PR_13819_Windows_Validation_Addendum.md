# Windows validation addendum for PR #13819

Prepared text only. This addendum has not been posted to the upstream pull request.

Functional head: `66f894bb118d7202cecfe240ae0e3efe1646c6c5`.
Base: `6944234080980b32f2c12afb98b693d3a55a01e7`.
Windows Server 2022, Flutter 3.50.1 (`ae9b586f34a8443573f82ef57c3bf914a908cbf7`), Dart 3.14.0.

- Baseline: 3 passed and exactly 3 expected failures (spaceBetween, spaceAround, spaceEvenly), exit 1.
- Patched complete NavigationRail and NavigationRailTheme suites: 121 passed, 0 failed, 0 skipped, exit 0.
- Repository formatting and package/example analysis: exit 0.
- Repository metadata validation: exit 1, Missing version change. The pending changelog exists; the batch validator uses slash splitting on a native Windows file path and fails to identify its basename.
- Repository license scan: exit 1 on both the unchanged upstream base and the patch, with the same 50 third-party file paths. No license checks were waived.
- Package publish-check dry run and restored-source diff: exit 0. No package was published.
- A diagnostic tip comparison exited 128 because the shallow checkout lacked the functional commit object. Separate Git tree API reads confirm identical packages, script and third_party subtrees between the functional and CI commits; this is separate evidence, not a passing command.

Evidence:
- [Windows regression run46649365947](https://github.com/GianSandoval5/packages/actions/runs/46649365947), CI head `f73d130b643259816df4636abe5d33fb3015bdf7`.
- [Remaining checks and unchanged license baseline46650127556](https://github.com/GianSandoval5/packages/actions/runs/46650127556), CI head `1e01dbdf4e60da8980cc1d1a01eb10bd0df1ab53`.
- Both overall Windows jobs remain failed. The previous Linux run remains documented separately.

The functional branch is unchanged. Not run: manual visual Windows app inspection, assistive-technology sessions, physical devices, Android/iOS app builds, or the entire material_ui test suite.

Keep this pull request in draft. Windows widget regression coverage is verified, while the repository tool failures and upstream gates remain explicit. No agreement or personal checklist item was signed or completed on Gian's behalf.
