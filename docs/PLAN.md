# Packaging plan

**Status: approved by Markus on 28 December 2026. Storage (section 4) is still open. Nothing has been built or tested.**
Versions checked on 28 December 2026.

## In short
- We build one **set** of packages together for Fedora 45, on GitHub.
- Each set gets a fixed number. The image names the set it wants, so we can always go back.
- We write our own recipes. Nothing is taken from another person's package collection.

## 1. Packages

### Stage 1: Hyprland alone (the next task)

| Package | Version | Fedora 45 has | Why |
|---|---|---|---|
| hyprutils | 0.14.5 | 0.7.1, too old | base library |
| hyprlang | 0.6.8 | 0.6.4, too old | settings files |
| hyprgraphics | 0.9.0 | 0.1.5, too old | pictures and text |
| hyprcursor | 0.1.14 | 0.1.11 (new enough, rebuilt against our hyprutils) | pointers |
| hyprwayland-scanner | 0.4.6 | 0.4.2 (new enough, rebuilt with the set) | build tool |
| hyprland-protocols | 0.8.0 | 0.4.0, too old | build tool |
| aquamarine | 0.16.0 | none | screen and input layer |
| hyprwire | 0.3.1 | none | needed by `hyprctl` |
| Hyprland | 0.57.2 | none | the window manager |

Also needed for building only: glaze 7.2.0 (the version Hyprland 0.57.2 asks for), as a fixed, checksummed download.

### Stage 2: title bar and shell

| Package | Version | Note |
|---|---|---|
| hyprbars | commit `2e03a09a` of hyprland-plugins | the commit the plugin authors pin to Hyprland 0.57.2 |
| quickshell | 0.3.2 | Fedora has 0.2.1. Built without its crash reporter, which needs a library (cpptrace) Fedora lacks |

### Stage 3: companions

| Package | Version | State in the package list |
|---|---|---|
| xdg-desktop-portal-hyprland | 1.5.0 | proposed |
| hyprlock | 0.9.8 | proposed |
| hypridle | 0.1.8 | proposed |
| hyprsunset | 0.4.0 | proposed |
| hyprtoolkit | 0.9.0 | needed by the next two |
| hyprpolkitagent | 0.2.0 | proposed |
| hyprland-guiutils | 0.2.2 | Hyprland's own small dialog windows (decided: include) |
| hyprpaper | 0.8.5 | left out (decided) |

## 2. Recipes
- One RPM recipe (`.spec`) per package, written here from each project's own build instructions.
- `lionheartp/Hyprland` is not copied. Its licence and recipes have not been checked.
- One file, `versions.toml`, lists every version, source address and SHA-256 checksum. A download that does not match stops the build.
- Every package ships its licence file. The ones checked are BSD or LGPL, which may be passed on. hyprtoolkit and the others are checked again when their recipe is written.

## 3. Building
- GitHub Actions, in a Fedora 45 container.
- Packages are built in order, each against the ones just built.
- After the build, a **clean** Fedora 45 container installs the set, checks for missing libraries and runs `Hyprland --version`. Only then is it published.
- This shows that it installs and starts to answer. It does **not** show that a desktop session works. That needs the image in a VM.

## 4. Where finished packages are stored
**Recommended: GitHub's container store (`ghcr.io`).** Each set is one small container image holding the RPM files and their index.
- Name: `ghcr.io/markus-peter/avola-starhaven:f45-YYYYMMDD.N`. A number is never reused.
- Every set has a fingerprint (digest). The image build asks for that exact fingerprint.
- Old sets are not deleted.
- Markus switches the package to "public" once, after the first publish.

**Other choice: GitHub Releases.** The files are easier to download by hand, but the image build has to fetch and check each one itself.

## 5. How the image installs and verifies
This is a proposal for the Image agent; its repository is not changed by this plan.
1. The image recipe names the set by fingerprint. The download fails if the content differs.
2. GitHub adds a proof of origin ("artifact attestation") when the set is built. The image workflow checks that it came from this repository's `main` branch. There is no signing key for us to keep.
3. The set is attached to the build step only. `dnf` installs from it, ranked above Fedora, so Fedora's old libraries are never picked. The set does not stay in the finished image.
4. The RPM files themselves are not signed; steps 1 and 2 replace that check.
5. The build fails if a package did not come from the set, or if `Hyprland --version` does not answer.

## 6. Keeping the set in step
- hyprbars must match the exact Hyprland version. Both change together or not at all.
- Quickshell must be rebuilt whenever Fedora's Qt version changes, or it can crash. Fedora 45 is updating Qt at the moment (some parts 6.11.2, some 6.12.1). The image build must refuse a set built for another Qt version.
- A version check reports new releases and what they would break. It changes nothing by itself.

## 7. What Markus decides

| Question | Recommendation | Your answer and remarks |
|---|---|---|
| Is this plan approved? | yes | yes |
| Storage: `ghcr.io` or Releases? | `ghcr.io` | open: asked for an explanation |
| Own recipes instead of copying? | own | own |
| May I add a workflow file (`.github/workflows/`) for stage 1? | yes, only for building and publishing packages | yes |
| hyprpaper (background)? | leave out; the Avola shell draws it | as suggested: leave out |
| hyprland-guiutils? | include | include |

## Not verified
- No package was built. Version needs were read from the build files of the main projects; Fedora's build dependencies have not been installed, so something may still be missing.
- Fedora versions come from Fedora's package lookup (`mdapi.fedoraproject.org`). Some are still in Fedora's testing area.
- That `dnf` in `base-atomic:45` installs the set as described.
- The first task after approval: stage 1.
