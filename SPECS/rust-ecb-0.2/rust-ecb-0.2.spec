# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name ecb
%global full_version 0.2.1
%global pkgname ecb-0.2

Name:           rust-ecb-0.2
Version:        0.2.1
Release:        %autorelease
Summary:        Electronic codebook mode for block ciphers
License:        MIT OR Apache-2.0
URL:            https://github.com/RustCrypto/block-modes
#!RemoteAsset:  sha256:26f2a8b3e564eba0877223dc343703ad0385794e882e6d13f3a4dd5c6b1f41ac
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}

Requires:       crate(cipher-0.5/default) >= 0.5.0

%description
The ecb crate implements electronic codebook (ECB) encryption and
decryption for RustCrypto block ciphers.

%package     -n %{name}+alloc
Summary:        Rust ecb feature "alloc"
Provides:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(cipher-0.5/alloc) >= 0.5.0

%description -n %{name}+alloc
This package pulls in the dependencies for the "alloc" feature of the ecb
crate.

%package     -n %{name}+block-padding
Summary:        Rust ecb feature "block-padding" and 1 more
Provides:       crate(%{pkgname}/block-padding) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(cipher-0.5/block-padding) >= 0.5.0

%description -n %{name}+block-padding
This package pulls in the dependencies for the "block-padding" feature of
the ecb crate.

It also provides the "default" feature.

%package     -n %{name}+zeroize
Summary:        Rust ecb feature "zeroize"
Provides:       crate(%{pkgname}/zeroize) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(cipher-0.5/zeroize) >= 0.5.0

%description -n %{name}+zeroize
This package pulls in the dependencies for the "zeroize" feature of the ecb
crate.

%files
%license LICENSE-APACHE
%license LICENSE-MIT
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
