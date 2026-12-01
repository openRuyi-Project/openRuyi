# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-framebuffer
%define go_import_path  github.com/orangecms/go-framebuffer
%define commit_id a0700d90c3300dbfbfe710c117154015bee3d208

Name:           go-github-orangecms-go-framebuffer
Version:        0+git20200613.a0700d9
Release:        %autorelease
Summary:        Linux framebuffer access for Go
License:        BSD-3-Clause
URL:            https://github.com/orangecms/go-framebuffer
#!RemoteAsset:  sha256:8b42fcca435062db05dd4bb40456074c3fbf75da09e3bed0b59fc8981efc929a
Source0:        https://github.com/orangecms/go-framebuffer/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Framebuffer: use the fork import path in the example.
Patch2000:      2000-fix-example-import-path.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package exposes Linux framebuffer devices through Go image and
drawing interfaces.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
