# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           ftp
%define go_import_path  github.com/jlaffaye/ftp
%define commit_id       2ec04ba41be06d0b7a7f36535d0a61c34d217810

Name:           go-github-jlaffaye-ftp
Version:        0+git20261123.2ec04ba
Release:        %autorelease
Summary:        Implements a FTP client as described in RFC 959
License:        ISC
URL:            https://github.com/jlaffaye/ftp
#!RemoteAsset:  sha256:e5b5785b457993bda804b9d8007271d10adccf1fbe0fe4a4c4a6cc306fd30ec2
Source0:        https://github.com/jlaffaye/ftp/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(github.com/jlaffaye/ftp) = %{version}

%description
FTP client library implementing file transfers, directory listings and
connection management according to RFC 959.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
