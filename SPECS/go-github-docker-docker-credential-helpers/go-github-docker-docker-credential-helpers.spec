# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           docker-credential-helpers
%define go_import_path  github.com/docker/docker-credential-helpers

# The pass helper and platform keychain tests require host services/tools.
%define go_test_exclude %{go_import_path}/pass
# The secretservice packages require desktop keyring libraries unavailable in OBS.
%define go_test_exclude_glob %{go_import_path}/secretservice*

Name:           go-github-docker-docker-credential-helpers
Version:        0.9.9
Release:        %autorelease
Summary:        Docker-credential-helpers is a suite of programs to use native stores to keep Docker credentials safe
License:        MIT
URL:            https://github.com/docker/docker-credential-helpers
#!RemoteAsset:  sha256:155207a534d52b2182bb140e532a434d2cc970bd523863d3c5b21472ec9400d6
Source0:        https://github.com/docker/docker-credential-helpers/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

# No importable Go package is installed at this path, so the macro does not generate it.
Provides:       go(github.com/docker/docker-credential-helpers) = %{version}

%description
Go libraries for Docker credential helpers and native credential stores.

%prep -a
# Use the distribution-provided dependencies instead of the vendored copies.
rm -rf vendor

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
