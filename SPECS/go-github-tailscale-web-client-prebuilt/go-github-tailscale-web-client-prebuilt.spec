# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           web-client-prebuilt
%define go_import_path  github.com/tailscale/web-client-prebuilt
%define commit_id e0ed2d0d0fea36f1a3d11a2724eabed86e333bfd

Name:           go-github-tailscale-web-client-prebuilt
Version:        0+git20260917.e0ed2d0
Release:        %autorelease
Summary:        Embedded web client assets for Tailscale
License:        BSD-3-Clause
URL:            https://github.com/tailscale/web-client-prebuilt
#!RemoteAsset:  sha256:ad659362a18fda443394cf69fba2b4fc75a24bb57f0675a07d8df27e834259f9
Source0:        https://github.com/tailscale/web-client-prebuilt/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package embeds the upstream Tailscale web client assets and exposes
them through the Go filesystem interface.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
