# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           ar
%define go_import_path  github.com/blakesmith/ar
%define commit_id       809d4375e1fb5bb262c159fc3ec2e7a86a8bfd28

Name:           go-github-blakesmith-ar
Version:        0+git20190502.809d437
Release:        %autorelease
Summary:        Unix ar archive reader and writer for Go
License:        MIT
URL:            https://github.com/blakesmith/ar
#!RemoteAsset:  sha256:4e16785340ed0d9987c8793198e70b1a544515be7a1f916a746fde9af49e5c94
Source0:        https://github.com/blakesmith/ar/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Disable Go 1.26 vet format-string checks on older test helpers.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
github.com/blakesmith/ar provides a streaming Go library for reading and
writing Unix ar archives used by Debian packages and static libraries.

%files
%doc README.md
%license COPYING
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
