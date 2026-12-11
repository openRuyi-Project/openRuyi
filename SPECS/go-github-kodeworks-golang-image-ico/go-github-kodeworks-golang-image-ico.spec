# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           golang-image-ico
%define go_import_path  github.com/Kodeworks/golang-image-ico
%define commit_id 73f0f4cfade9008b7c0938a8224ececaa7733883

Name:           go-github-kodeworks-golang-image-ico
Version:        0+git20141118.73f0f4c
Release:        %autorelease
Summary:        ICO image encoder for Go
License:        BSD-3-Clause
URL:            https://github.com/Kodeworks/golang-image-ico
#!RemoteAsset:  sha256:b1fff917cd8e72ba78d5e902f0d53b7aafd11f63a43d8d336d3aacb48b23a7c8
Source0:        https://github.com/Kodeworks/golang-image-ico/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package encodes Go images in the Windows ICO image format.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
