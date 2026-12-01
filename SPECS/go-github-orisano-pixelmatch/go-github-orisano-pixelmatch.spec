# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           pixelmatch
%define go_import_path  github.com/orisano/pixelmatch
%define commit_id fb0b55479cde89fd42234927a9e27786d459dd89

Name:           go-github-orisano-pixelmatch
Version:        0+git20220722.fb0b554
Release:        %autorelease
Summary:        Pixel image comparison for Go
License:        MIT
URL:            https://github.com/orisano/pixelmatch
#!RemoteAsset:  sha256:387434437d128d0143da05189f0e1330c5e5979a768fc6863bb43a41b0477537
Source0:        https://github.com/orisano/pixelmatch/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Pixelmatch compares raster images with anti-aliasing detection and
configurable color difference thresholds.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
