# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           fsevents
%define go_import_path  github.com/fsnotify/fsevents

# This is a macOS-only library; upstream tests require FSEvents.
%define go_test_exclude_glob %{go_import_path}*

Name:           go-github-fsnotify-fsevents
Version:        0.2.0
Release:        %autorelease
Summary:        Provides file system notifications on macOS
License:        BSD-3-Clause
URL:            https://github.com/fsnotify/fsevents
#!RemoteAsset:  sha256:23405fe675d45cbe685b176a6d897d3e5da0ece3f98211fc7473d5d4a0109a36
Source0:        https://github.com/fsnotify/fsevents/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

# No importable Go package is installed at this path, so the macro does not generate it.
Provides:       go(github.com/fsnotify/fsevents) = %{version}

%description
macOS FSEvents backend for fsnotify.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
