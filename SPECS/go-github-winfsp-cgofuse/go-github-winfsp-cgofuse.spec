# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           cgofuse
%define go_import_path  github.com/winfsp/cgofuse
%define commit_id       2fa812d1bdc77bb86c4bbf17bf4745d11674b85b

Name:           go-github-winfsp-cgofuse
Version:        0+git20261212.2fa812d
Release:        %autorelease
Summary:        Cross-platform FUSE bindings for Go
License:        MIT
URL:            https://github.com/winfsp/cgofuse
#!RemoteAsset:  sha256:9e9050dbadab64c24ac7b631a205424c9b396ed447376f00ac3ca8e7780cc2fe
Source0:        https://github.com/winfsp/cgofuse/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# fuse: load the current FUSE 3 shared library soname
Patch2000:      2000-support-current-fuse3-soname.patch

# OBS workers may lack /dev/fuse; run these two mount tests below when available.
BuildOption(check):  -tags=fuse3 -skip '^(TestUnmount|TestSignal)$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  pkgconfig(fuse3)

Provides:       go(%{go_import_path}) = %{version}

%description
Cgofuse exposes FUSE filesystem interfaces to Go applications,
including callbacks for file operations and mounting.

%check -a
if [ -c /dev/fuse ]; then
    go test -v -tags=fuse3 -run '^(TestUnmount|TestSignal)$' %{go_import_path}/fuse
fi

%files
%doc README.md
%license LICENSE.txt
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
