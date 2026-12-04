# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name selectors
%global full_version 0.40.0
%global pkgname selectors-0.40

Name:           rust-selectors-0.40
Version:        0.40.0
Release:        %autorelease
Summary:        CSS selector parser and matcher
License:        MPL-2.0
URL:            https://github.com/servo/stylo
#!RemoteAsset:  sha256:eeee001a77567bb05e71652718d3ff76d8697c151ac523e68e9513194eb2b75a
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

# Omit optional integrations without packaged dependencies.
Patch2001:      2001-disable-unavailable-features.patch

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/bench) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

Requires:       crate(bitflags-2/default) >= 2.0.0
Requires:       crate(cssparser-0.37/default) >= 0.37.0
Requires:       crate(derive-more-2/add) >= 2.0.0
Requires:       crate(derive-more-2/add-assign) >= 2.0.0
Requires:       crate(derive-more-2/default) >= 2.0.0
Requires:       crate(log-0.4/default) >= 0.4.0
Requires:       crate(new-debug-unreachable-1/default) >= 1.0.0
Requires:       crate(phf-0.13/default) >= 0.13.0
Requires:       crate(phf-codegen-0.13) >= 0.13.0
Requires:       crate(precomputed-hash-0.1/default) >= 0.1.0
Requires:       crate(rustc-hash-2/default) >= 2.1.1
Requires:       crate(servo-arc-0.4/default) >= 0.4.3
Requires:       crate(smallvec-1/default) >= 1.0.0

%description
The selectors crate parses and serializes CSS selectors and matches them
against a tree of elements supplied by the caller.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
