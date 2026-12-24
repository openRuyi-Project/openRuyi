# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global opencode_version 2.6.7
%global pty_protocol 9
%global ghostty_commit ab0b9da9e88fcb4b0533a1854e84628f663930af
%global uucode_commit d500967026220f5e283088dc69e95aa79cdaa5a0

Name:           opencode-pty
Version:        0.6.1
Release:        %autorelease
Summary:        Persistent terminal service for OpenCode
License:        MIT AND Unicode-3.0 AND (MIT OR Apache-2.0) AND (BSD-2-Clause OR Apache-2.0)
URL:            https://opencode.ai/
VCS:            git:https://github.com/anomalyco/opencode.git
#!RemoteAsset:  sha256:0f77d5d2b259c8149bc89bbb5ef4d18cc659f336c64bca553aa8f103f2ef1f1c
Source0:        https://github.com/anomalyco/opencode/archive/refs/tags/v%{opencode_version}.tar.gz#/opencode-%{opencode_version}.tar.gz
# The checked-in Rust bindings require this exact Ghostty revision.
#!RemoteAsset:  sha256:651ffa67e98060bc41aac04fcab45f71fb9998eb265957d85a89218ecf94d50b
Source1:        https://github.com/ghostty-org/ghostty/archive/%{ghostty_commit}.tar.gz#/ghostty-%{ghostty_commit}.tar.gz
# This uucode revision builds Unicode 17 tables with Zig 0.17.
#!RemoteAsset:  sha256:94e85a3754410df19d08344e3ed562a6a4cd7b6e0c5fbce7de55b54b6e9eca66
Source2:        https://github.com/jacobsandlund/uucode/archive/%{uucode_commit}.tar.gz#/uucode-%{uucode_commit}.tar.gz
BuildSystem:    rust

# Upstream-Commit: https://github.com/anomalyco/opentui/commit/269db3ee43519e7a334f8569588d55ffdca9954b
# Simon Klee's Zig 0.17 port, restricted to matching Ghostty source hunks.
Patch1000:      1000-ghostty-zig-0.17.patch
# Use the verified source archive instead of fetching a Git checkout.
Patch2000:      2000-build-pty-offline.patch
# Adapt the remaining VT code and build the static C API with local tables.
Patch2001:      2001-build-ghostty-vt.patch

BuildRequires:  rust
BuildRequires:  rust-rpm-macros
BuildRequires:  zig >= 0.17.1
BuildRequires:  zig <= 0.17.1
# TakoPack-generated dependencies.
BuildRequires:  crate(anyhow-1/default) >= 1.0.0
BuildRequires:  crate(base64-0.22/default) >= 0.22.0
BuildRequires:  crate(crossbeam-channel-0.5/default) >= 0.5.0
BuildRequires:  crate(crossbeam-utils-0.8/default) >= 0.8.0
BuildRequires:  crate(fs2-0.4/default) >= 0.4.0
BuildRequires:  crate(libc-0.2/default) >= 0.2.0
BuildRequires:  crate(nix-0.28/default) >= 0.28.0
BuildRequires:  crate(nix-0.28/poll) >= 0.28.0
BuildRequires:  crate(nix-0.28/process) >= 0.28.0
BuildRequires:  crate(nix-0.28/term) >= 0.28.0
BuildRequires:  crate(nix-0.28/user) >= 0.28.0
BuildRequires:  crate(portable-pty-0.9/default) >= 0.9.0
BuildRequires:  crate(rand-0.9/default) >= 0.9.0
BuildRequires:  crate(serde-1/default) >= 1.0.0
BuildRequires:  crate(serde-1/derive) >= 1.0.0
BuildRequires:  crate(serde-json-1/default) >= 1.0.0
BuildRequires:  crate(sha2-0.10/default) >= 0.10.0
BuildRequires:  crate(shell-words-1/default) >= 1.1.0
BuildRequires:  crate(windows-sys-0.61/default) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-foundation) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-globalization) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-security) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-security-authorization) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-storage-filesystem) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-system-io) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-system-jobobjects) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-system-pipes) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-system-threading) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-system-windowsprogramming) >= 0.61.2

Provides:       %{name}(protocol) = %{pty_protocol}
Provides:       bundled(ghostty) = 1.3.2~dev.git%{ghostty_commit}
Provides:       bundled(uucode) = 0.2.0.git%{uucode_commit}

%description
OpenCode PTY runs terminal processes in a persistent service. It maintains
terminal state with Ghostty and lets clients reconnect to running sessions
and replay their output.

# OpenCode and Ghostty have separate source roots and patch sets.
%prep
%autosetup -N -n opencode-%{opencode_version} -a 1
%patch -P 2000 -p1
test "$(cat packages/process-daemon/ghostty-revision)" = "%{ghostty_commit}"
pushd ghostty-%{ghostty_commit}
%patch -P 1000 -p1
%patch -P 2001 -p1
mkdir uucode
tar -xf %{SOURCE2} --strip-components=1 -C uucode
popd
%rust_setup_registry

%build -p
# Leave symbols and DWARF intact for RPM to split into the debuginfo package.
export CARGO_PROFILE_RELEASE_STRIP=none
export CARGO_PROFILE_RELEASE_DEBUG=2
export GHOSTTY_SOURCE_DIR="$PWD/ghostty-%{ghostty_commit}"
export ZIG_GLOBAL_CACHE_DIR="$PWD/.zig-global-cache"
export OPENCODE_ZIG_CPU=baseline
cd packages/process-daemon

# The Rust build system leaves binary installation to the package.
%install
install -Dpm0755 packages/process-daemon/target/release/%{name} %{buildroot}%{_bindir}/%{name}
install -d notices
cd ghostty-%{ghostty_commit}
cp --parents -p LICENSE uucode/LICENSE.md uucode/licenses/* ../notices/

%check -p
# Use the same VT sources and CPU baseline for the Rust and PTY integration tests.
export GHOSTTY_SOURCE_DIR="$PWD/ghostty-%{ghostty_commit}"
export ZIG_GLOBAL_CACHE_DIR="$PWD/.zig-global-cache"
export OPENCODE_ZIG_CPU=baseline
cd packages/process-daemon

%check -a
# Check the installed service version and protocol banner.
%{buildroot}%{_bindir}/%{name} --version | grep -Fx '%{name} %{version} (protocol %{pty_protocol})'

%files
%doc packages/process-daemon/README.md
%license packages/process-daemon/LICENSE notices
%{_bindir}/opencode-pty

%changelog
%autochangelog
