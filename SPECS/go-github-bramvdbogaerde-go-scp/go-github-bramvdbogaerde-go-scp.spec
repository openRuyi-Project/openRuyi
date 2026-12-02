# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-scp
%define go_import_path  github.com/bramvdbogaerde/go-scp

Name:           go-github-bramvdbogaerde-go-scp
Version:        1.6.1
Release:        %autorelease
Summary:        SCP file transfers over SSH for Go
License:        MPL-2.0
URL:            https://github.com/bramvdbogaerde/go-scp
#!RemoteAsset:  sha256:a4f6296b8a1cfd912354f403f9157b76a6fb79e3df898ece1351f82e1e6c046f
Source0:        https://github.com/bramvdbogaerde/go-scp/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Upstream's transfer tests require a Docker SSH server on port 2244
# and a shared /data volume. Compile them, but skip only those cases.
BuildOption(check):  -skip '^(TestCopy|TestMultipleUploadsAndDownloads|TestDownloadFile|TestDownloadFileInfo|TestTimeoutDownload|TestContextCancelDownload|TestDownloadBadLocalFilePermissions|TestFileNotFound|TestUserSuppliedSSHClientDoesNotClose|TestSSHClientNoLeak)$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/crypto)

Requires:       go(golang.org/x/crypto)

%description
This library transfers files over SSH using the SCP protocol. It supports
existing SSH clients and configurable authentication and transfer options.

%files
%doc README.md
%license LICENSE.txt
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
