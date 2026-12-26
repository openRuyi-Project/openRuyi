# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           fsnotify
%define go_import_path  github.com/tilt-dev/fsnotify
%define commit_id fff9c274a375301ae46812f257aa68393790c45b

Name:           go-github-tilt-dev-fsnotify
Version:        1.4.8+git20220602.fff9c27
Release:        %autorelease
Summary:        Provides a platform-independent interface for file system notifications
License:        BSD-3-Clause
URL:            https://github.com/tilt-dev/fsnotify
#!RemoteAsset:  sha256:542b869887e7092179ab32df8df5193319cec941efd2d664c27a7b765dfea56d
Source0:        https://github.com/tilt-dev/fsnotify/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/sys)

Provides:       go(github.com/tilt-dev/fsnotify) = %{version}

Requires:       go(golang.org/x/sys)

%description
Go cross-platform file notification library.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
