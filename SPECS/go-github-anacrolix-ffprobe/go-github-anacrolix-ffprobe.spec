# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           ffprobe
%define go_import_path  github.com/anacrolix/ffprobe

Name:           go-github-anacrolix-ffprobe
Version:        1.1.0
Release:        %autorelease
Summary:        FFprobe media inspection for Go
License:        MPL-2.0
URL:            https://github.com/anacrolix/ffprobe
#!RemoteAsset:  sha256:b62a501119b51bbfed6df104957b0af8b57e42f2f0b52f14754229b49d0f3a4b
Source0:        https://github.com/anacrolix/ffprobe/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  ffmpeg
BuildRequires:  go(github.com/anacrolix/envpprof)
BuildRequires:  go(github.com/anacrolix/missinggo)
BuildRequires:  go(github.com/bradfitz/iter)
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)

Provides:       go(%{go_import_path}) = %{version}

%description
This library invokes FFprobe and exposes media stream metadata through
Go data structures.

%files
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
