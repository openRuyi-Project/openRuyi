# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name cssparser
%global full_version 0.37.0
%global pkgname cssparser-0.37

Name:           rust-cssparser-0.37
Version:        0.37.0
Release:        %autorelease
Summary:        CSS tokenizer and parser
License:        MPL-2.0
URL:            https://github.com/servo/rust-cssparser
#!RemoteAsset:  sha256:8c9cdaae01d5ed7882b04d795e7f752f46ff52d2fa3b50a20d28c464510bba98
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

# Omit optional integrations without packaged dependencies.
Patch2001:      2001-disable-unavailable-features.patch

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/bench) = %{version}
Provides:       crate(%{pkgname}/skip-long-tests) = %{version}

Requires:       crate(dtoa-short-0.3/default) >= 0.3.0
Requires:       crate(itoa-1/default) >= 1.0.0
Requires:       crate(smallvec-1/default) >= 1.0.0

%description
cssparser tokenizes CSS and provides parsing primitives based on CSS Syntax
Level 3.

%package     -n %{name}+default
Summary:        CSS Syntax Level 3 - feature "default"
Provides:       crate(%{pkgname}/default) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/fast-match-byte) = %{version}
Requires:       crate(%{pkgname}/fast-match-color) = %{version}

%description -n %{name}+default
This package pulls in the dependencies for the "default" feature of the
cssparser crate.

%package     -n %{name}+fast-match-byte
Summary:        CSS Syntax Level 3 - feature "fast_match_byte"
Provides:       crate(%{pkgname}/fast-match-byte) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(cssparser-macros-0.7/default) >= 0.7.0

%description -n %{name}+fast-match-byte
This package pulls in the dependencies for the "fast_match_byte" feature of
the cssparser crate.

%package     -n %{name}+fast-match-color
Summary:        CSS Syntax Level 3 - feature "fast_match_color"
Provides:       crate(%{pkgname}/fast-match-color) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(phf-0.13/default) >= 0.13.1
Requires:       crate(phf-0.13/macros) >= 0.13.1

%description -n %{name}+fast-match-color
This package pulls in the dependencies for the "fast_match_color" feature
of the cssparser crate.

%package     -n %{name}+serde
Summary:        CSS Syntax Level 3 - feature "serde"
Provides:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0

%description -n %{name}+serde
This package pulls in the dependencies for the "serde" feature of the
cssparser crate.

%files
%license LICENSE
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
