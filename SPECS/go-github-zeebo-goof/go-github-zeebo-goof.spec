# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           goof
%define go_import_path  github.com/zeebo/goof
%define commit_id       e9457bc944773b3deb46328ec3445df61d611afb

Name:           go-github-zeebo-goof
Version:        0+git20261212.e9457bc
Release:        %autorelease
Summary:        Go parser extensions for runtime inspection
License:        Apache-2.0
URL:            https://github.com/zeebo/goof
#!RemoteAsset:  sha256:bfd3272de598a23b45bec3fb3888d5af81bd028a1b71fb3435e5be2c2ecbefdd
Source0:        https://github.com/zeebo/goof/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/zeebo/errs)

Requires:       go(github.com/zeebo/errs)

Provides:       go(%{go_import_path}) = %{version}

%description
Goof provides Go syntax parsing utilities used by runtime inspection
and expression evaluation tools.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
