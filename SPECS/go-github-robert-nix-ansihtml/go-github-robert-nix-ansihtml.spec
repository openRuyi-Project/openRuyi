# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           ansihtml
%define go_import_path  github.com/robert-nix/ansihtml

Name:           go-github-robert-nix-ansihtml
Version:        1.0.1
Release:        %autorelease
Summary:        ANSI terminal output to HTML conversion for Go
License:        MIT
URL:            https://github.com/robert-nix/ansihtml
#!RemoteAsset:  sha256:767bfbe7302062899f4303fd18aa1a6aa9e334108b3af7a3adad22052b26ea65
Source0:        https://github.com/robert-nix/ansihtml/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(%{go_import_path}) = %{version}

%description
Ansihtml converts ANSI terminal escape sequences and text to HTML.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
