# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           cdproto
%define go_import_path  github.com/chromedp/cdproto
%define commit_id dc233986426fef9845a8ce24e74beee77290c96d

Name:           go-github-chromedp-cdproto
Version:        0+git20260714.dc23398
Release:        %autorelease
Summary:        Chrome DevTools Protocol bindings for Go
License:        MIT
URL:            https://github.com/chromedp/cdproto
#!RemoteAsset:  sha256:f50a705b548ffd4d676f575cd488fb249734cf37270c4bac56fa57b64aff00f4
Source0:        https://github.com/chromedp/cdproto/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/chromedp/sysutil)
BuildRequires:  go(github.com/go-json-experiment/json)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/chromedp/sysutil)
Requires:       go(github.com/go-json-experiment/json)

%description
Cdproto provides generated Go types and commands for the Chrome DevTools
Protocol.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
