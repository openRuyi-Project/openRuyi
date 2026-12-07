# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global commit dbcc2aa4164c3e20466c520b7c439562f2ee8e26
%global shortcommit dbcc2aa

Name:           easybox
Version:        0.1+git20261208.%{shortcommit}
Release:        %autorelease
Summary:        Rust multicall command-line utilities for Linux
License:        MulanPSL-2.0 AND MIT
URL:            https://gitcode.com/openeuler/easybox
#!RemoteAsset:  git+https://gitcode.com/openeuler/easybox.git#%{commit}
#!CreateArchive
Source0:        easybox-%{commit}.tar.gz
BuildSystem:    rust

# Scope workspace to base32, md5sum, and sha256sum applets, relax exact version pins, and use phf 0.11.
Patch2000:      2000-adapt-cargo-deps-for-openruyi.patch

BuildOption(prep):  -n easybox-%{commit}
BuildOption(build):  --bin easybox --no-default-features --features base32,md5sum,sha256sum

BuildRequires:  rust
BuildRequires:  rust-rpm-macros
# TakoPack-generated dependencies.
BuildRequires:  crate(clap-3/cargo) >= 3.2.0
BuildRequires:  crate(clap-3/default) >= 3.2.0
BuildRequires:  crate(clap-3/wrap-help) >= 3.2.0
BuildRequires:  crate(clap-complete-3/default) >= 3.1.0
BuildRequires:  crate(getrandom-0.3/default) >= 0.3.4
BuildRequires:  crate(once-cell-1/default) >= 1.19.0
BuildRequires:  crate(os-display-0.1/default) >= 0.1.3
BuildRequires:  crate(phf-0.11/default) >= 0.11.0
BuildRequires:  crate(phf-codegen-0.11) >= 0.11.0
BuildRequires:  crate(regex-1/default) >= 1.10.5
BuildRequires:  crate(tempfile-3/default) >= 3.25.0
BuildRequires:  crate(textwrap-0.16/default) >= 0.16.1
BuildRequires:  crate(textwrap-0.16/terminal-size) >= 0.16.1
BuildRequires:  crate(unicode-width-0.1/default) >= 0.1.13
# Additional dependencies required by OBS builds.
BuildRequires:  crate(data-encoding-2/default) >= 2.1.0
BuildRequires:  crate(data-encoding-macro-0.1/default) >= 0.1.12
BuildRequires:  crate(dunce-1/default) >= 1.0.0
BuildRequires:  crate(errno-0.3/default) >= 0.3.9
BuildRequires:  crate(glob-0.3/default) >= 0.3.0
BuildRequires:  crate(md-5-0.10/default) >= 0.10.6
BuildRequires:  crate(thiserror-1/default) >= 1.0.0
BuildRequires:  crate(wild-2/default) >= 2.0.0
BuildRequires:  crate(z85-3/default) >= 3.0.5

%description
easybox is a Rust multicall implementation of common Linux command-line
utilities. This initial package enables the base32, md5sum, and sha256sum
applets behind the explicit easybox entry point alongside coreutils.

%prep -a
rm -f Cargo.lock

%install
install -Dm0755 target/release/easybox %{buildroot}%{_bindir}/easybox

%check
# Upstream tests compile the full 33-applet workspace dev-dependency set,
# which is not applicable to this 3-applet subset build.

%files
%doc README.md README.en.md
%license LICENSE
%{_bindir}/easybox

%changelog
%autochangelog
