# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name weezl
%global full_version 0.2.1
%global pkgname weezl-0.2

Name:           rust-weezl-0.2
Version:        0.2.1
Release:        %autorelease
Summary:        LZW compression and decompression library
License:        MIT OR Apache-2.0
URL:            https://github.com/image-rs/weezl
#!RemoteAsset:  sha256:d4ca08e5ef825b65b056d9efbd95c8750683f0a6d0466d02e96dc2e4e360f3d2
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/alloc) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description
weezl provides a Lempel-Ziv-Welch (LZW) encoder and decoder for byte
buffers and streams.

%package     -n %{name}+async
Summary:        Fast LZW compression and decompression - feature "async"
Provides:       crate(%{pkgname}/async) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/futures) = %{version}
Requires:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+async
This package pulls in the dependencies for the "async" feature of the weezl
crate.

%package     -n %{name}+futures
Summary:        Fast LZW compression and decompression - feature "futures"
Provides:       crate(%{pkgname}/futures) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(futures-0.3/std) >= 0.3.12

%description -n %{name}+futures
This package pulls in the dependencies for the "futures" feature of the
weezl crate.

%files
%license LICENSE-APACHE
%license LICENSE-MIT
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
