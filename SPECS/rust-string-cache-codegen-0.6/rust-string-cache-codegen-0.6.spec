# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name string_cache_codegen
%global full_version 0.6.1
%global pkgname string-cache-codegen-0.6

Name:           rust-string-cache-codegen-0.6
Version:        0.6.1
Release:        %autorelease
Summary:        Code generator for static string caches
License:        MIT OR Apache-2.0
URL:            https://github.com/servo/string-cache
#!RemoteAsset:  sha256:585635e46db231059f76c5849798146164652513eb9e8ab2685939dd90f29b69
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

Requires:       crate(phf-generator-0.13/default) >= 0.13.0
Requires:       crate(phf-shared-0.13/default) >= 0.13.0
Requires:       crate(proc-macro2-1/default) >= 1.0.0
Requires:       crate(quote-1/default) >= 1.0.0

%description
string_cache_codegen generates Rust code for static sets of string atoms
used by the string_cache library.

%files
%license LICENSE-APACHE
%license LICENSE-MIT
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
