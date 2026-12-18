# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           dropbox-sdk-go-unofficial
%define go_import_path  github.com/dropbox/dropbox-sdk-go-unofficial/v6

Name:           go-github-dropbox-dropbox-sdk-go-unofficial-v6
Version:        6.6.2
Release:        %autorelease
Summary:        Dropbox API client for Go
License:        MIT
URL:            https://github.com/dropbox/dropbox-sdk-go-unofficial
#!RemoteAsset:  sha256:4dffac4341590b6233a62113c3be23da7a1eb9b81145dd6a08c943f95682c805
Source0:        https://github.com/dropbox/dropbox-sdk-go-unofficial/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/oauth2)

Provides:       go(%{go_import_path}) = %{version}

%description
This SDK provides Go bindings for the Dropbox API, including file,
sharing, team administration, and authentication operations.

%prep -a
# Package the complete v6 module from this monorepo archive.
cp LICENSE v6/
cp README.md v6/
find . -maxdepth 1 -mindepth 1 -not -name v6 -exec rm -rf {} +
shopt -s dotglob
mv v6/* .
rmdir v6

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
