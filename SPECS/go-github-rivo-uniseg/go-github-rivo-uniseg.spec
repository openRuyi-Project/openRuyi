# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           uniseg
%define go_import_path  github.com/rivo/uniseg
%define commit_id       3a370411ca0621a6400fa85b155933f1140609d4

Name:           go-github-rivo-uniseg
Version:        0.4.7+git20261110.3a37041
Release:        %autorelease
Summary:        Unicode Text Segmentation, Word Wrapping, and String Width Calculation in Go
License:        MIT
URL:            https://github.com/rivo/uniseg
#!RemoteAsset:  sha256:e026ee931ef36932a84bebbb9826ebe0eeda5a2a479a2964e4b39c20e7568ae6
Source0:        https://github.com/rivo/uniseg/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/rivo/uniseg) = %{version}

%description
This Go package implements Unicode Text Segmentation according to
Unicode Standard Annex #29 (https://unicode.org/reports/tr29/), Unicode
Line Breaking according to Unicode Standard Annex #14
(https://unicode.org/reports/tr14/) (Unicode version 18.0.0), and
monospace font string width calculation similar to wcwidth
(https://man7.org/linux/man-pages/man3/wcwidth.3.html).

%files
%license LICENSE*
%doc README*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
