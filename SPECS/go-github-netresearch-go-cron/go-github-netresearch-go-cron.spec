# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-cron
%define go_import_path  github.com/netresearch/go-cron

Name:           go-github-netresearch-go-cron
Version:        0.14.0
Release:        %autorelease
Summary:        Cron expression parser and job scheduler for Go
License:        MIT
URL:            https://github.com/netresearch/go-cron
#!RemoteAsset:  sha256:3c8ebe6fdb7071b6b2b747b9f18679150b5788db49bdd1d5251ce4ae50b9915a
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
# The upstream tests load named IANA time zones.
BuildRequires:  tzdata

Provides:       go(github.com/netresearch/go-cron) = %{version}

%description
This library parses cron expressions and schedules recurring Go jobs
with per-job time zones and middleware.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
