# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-vcard
%define go_import_path  github.com/emersion/go-vcard
%define commit_id       d854b7e0e2d39884e7ab42c5ab0bce2830a3687c

Name:           go-github-emersion-go-vcard
Version:        0+git20261212.d854b7e
Release:        %autorelease
Summary:        vCard parsing and encoding for Go
License:        MIT
URL:            https://github.com/emersion/go-vcard
#!RemoteAsset:  sha256:1562142fe8bdd2012ff810d3c5f651fdef2f1a892287472231743a3c71af5999
Source0:        https://github.com/emersion/go-vcard/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Go-vcard reads and writes vCard contact records, including structured
properties, parameters, and text escaping.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
