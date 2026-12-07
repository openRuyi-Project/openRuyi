# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global commit f5ce3e235f98cf1cd0123910439ce38c7294c165
%global shortcommit %(c=%{commit}; echo ${c:0:7})

Name:           cargo-buckal-bundles
Version:        0+git20261208.%{shortcommit}
Release:        %autorelease
Summary:        Starlark rules and helpers for cargo-buckal Buck2 builds
License:        MIT AND (MIT OR Apache-2.0)
URL:            https://github.com/buck2hub/buckal-bundles
#!RemoteAsset:  sha256:1629bc71f8637793c95dac640e00b86652cba6f1066d0d65506a4bb86c742fa2
Source0:        https://github.com/buck2hub/buckal-bundles/archive/%{commit}/buckal-bundles-%{commit}.tar.gz
BuildArch:      noarch

%description
Starlark build rules, configuration constraints, and Python build-script and
manifest helper scripts packaged as a local Buck2 cell for cargo-buckal.

%prep
%autosetup -n buckal-bundles-%{commit}

%build
# Pure Starlark rules and Python helper scripts; no compilation required.

%install
install -d %{buildroot}%{_datadir}/cargo-buckal/bundles
install -Dm0644 cargo_buildscript.bzl %{buildroot}%{_datadir}/cargo-buckal/bundles/cargo_buildscript.bzl
install -Dm0644 cargo_manifest.bzl %{buildroot}%{_datadir}/cargo-buckal/bundles/cargo_manifest.bzl
install -Dm0644 wrapper.bzl %{buildroot}%{_datadir}/cargo-buckal/bundles/wrapper.bzl
cp -a config tool %{buildroot}%{_datadir}/cargo-buckal/bundles/

%files
%doc README.md
%license LICENSE
%{_datadir}/cargo-buckal/

%changelog
%autochangelog
