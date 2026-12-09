# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           lipgloss-convert
%define go_import_path  github.com/knz/lipgloss-convert

Name:           go-github-knz-lipgloss-convert
Version:        0.1.0
Release:        %autorelease
Summary:        Text conversion for Lip Gloss styles
License:        Apache-2.0
URL:            https://github.com/knz/lipgloss-convert
#!RemoteAsset:  sha256:e812ebdc1b5a2326eb69683f473daf7c1463fe808beacd8c4242dd9e521764da
Source0:        %{url}/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Ignore derived getters that cannot round-trip through style setters.
Patch2000:      2000-export-only-importable-style-properties.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/charmbracelet/lipgloss)
BuildRequires:  go(github.com/kr/pretty)
BuildRequires:  go(github.com/pmezard/go-difflib/difflib)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/charmbracelet/lipgloss)

%description
This package imports and exports Lip Gloss styles using a text format.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
