# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           logrus-logstash-hook
%define go_import_path  github.com/bshuster-repo/logrus-logstash-hook

Name:           go-github-bshuster-repo-logrus-logstash-hook
Version:        1.0.0
Release:        %autorelease
Summary:        Logstash hook for logrus
License:        MIT
URL:            https://github.com/bshuster-repo/logrus-logstash-hook
#!RemoteAsset:  sha256:ca3672011bef46d10dc91fd7cce366bbaa14240bf0fdf89f366c1735d523a041
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/sirupsen/logrus)

Provides:       go(github.com/bshuster-repo/logrus-logstash-hook) = %{version}

Requires:       go(github.com/sirupsen/logrus)

%description
Logstash hook implementation for the Logrus structured logger in Go.

%files
%doc CHANGELOG.md
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
