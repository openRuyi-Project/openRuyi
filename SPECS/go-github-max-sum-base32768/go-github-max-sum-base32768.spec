# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           base32768
%define go_import_path  github.com/Max-Sum/base32768
%define commit_id       18e6ce5945fd3f5cccd17645266ef77bfc7d9984

Name:           go-github-max-sum-base32768
Version:        0+git20261212.18e6ce5
Release:        %autorelease
Summary:        Base32768 encoding for Go
License:        MIT
URL:            https://github.com/Max-Sum/base32768
#!RemoteAsset:  sha256:2e5843af601733a52c57508b96b32d4cdc7734c86bf51bcda31cf2c0752633e6
Source0:        https://github.com/Max-Sum/base32768/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Base32768 encodes binary data using a Unicode alphabet optimized for UTF-16.
This package provides encoding and decoding functions for Go applications.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
