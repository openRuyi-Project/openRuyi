# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name phf_shared
%global full_version 0.14.0
%global pkgname phf-shared-0.14

Name:           rust-phf-shared-0.14
Version:        0.14.0
Release:        %autorelease
Summary:        Shared support for perfect hash tables
License:        MIT
URL:            https://github.com/rust-phf/rust-phf
#!RemoteAsset:  sha256:c6fd9027e2d9319be6349febd1db4e8d02aa544921200c9b777720ac34a3aa89
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/ptrhash) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

Requires:       crate(siphasher-1/default) >= 1.0.0

%description
phf_shared provides hashing traits and functions used to generate and look
up entries in Rust PHF tables.

%package     -n %{name}+uncased
Summary:        Support code shared by PHF libraries - feature "uncased"
Provides:       crate(%{pkgname}/uncased) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(uncased-0.9) >= 0.9.9

%description -n %{name}+uncased
This package pulls in the dependencies for the "uncased" feature of the
phf_shared crate.

%package     -n %{name}+unicase
Summary:        Support code shared by PHF libraries - feature "unicase"
Provides:       crate(%{pkgname}/unicase) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(unicase-2/default) >= 2.8.1

%description -n %{name}+unicase
This package pulls in the dependencies for the "unicase" feature of the
phf_shared crate.

%files
%license LICENSE
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
