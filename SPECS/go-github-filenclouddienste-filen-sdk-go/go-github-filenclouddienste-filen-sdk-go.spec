# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           filen-sdk-go
%define go_import_path  github.com/FilenCloudDienste/filen-sdk-go
%define rclone_version  1.76.1

Name:           go-github-filenclouddienste-filen-sdk-go
Version:        0.0.42
Release:        %autorelease
Summary:        Filen cloud storage SDK for Go
License:        MIT
URL:            https://github.com/FilenCloudDienste/filen-sdk-go
#!RemoteAsset:  sha256:93baebd38cbe301200b7822a79bb96d26d330ede6d6651922043f4d0db92f024
Source0:        https://github.com/FilenCloudDienste/filen-sdk-go/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
# Use the target consumer sources to resolve the SDK/rclone build dependency cycle.
# This archive supplies real APIs during checks and is not installed.
#!RemoteAsset:  sha256:5fc4291ed3323bf39ea073b030b02afecf0b016d9e465b66d59f03781877cdaf
Source1:        https://github.com/rclone/rclone/archive/v%{rclone_version}.tar.gz#/rclone-%{rclone_version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# tests: allow offline test selection without account setup
Patch2000:      2000-allow-offline-test-selection.patch

# These integration entries require an authenticated Filen account and remote files.
BuildOption(check):  -skip '^(TestUploadsToGoDir|TestDownloadsFromTSDir|TestReadDirectories|TestSerialization|TestDirectoryActions|TestCaseInsensitivePaths|TestMoveDirectoryOverwrite|TestEmptyFileActions|TestNewWithAPIKey|TestFileActions|TestPartialRead|TestShareAndLink|TestChunkedUploadIntoLinkedDir)$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/adrg/xdg)
BuildRequires:  go(github.com/beorn7/perks)
BuildRequires:  go(github.com/cespare/xxhash/v2)
BuildRequires:  go(github.com/coreos/go-semver)
BuildRequires:  go(github.com/coreos/go-systemd/v22)
BuildRequires:  go(github.com/dromara/dongle)
BuildRequires:  go(github.com/ebitengine/purego)
BuildRequires:  go(github.com/go-chi/chi/v5)
BuildRequires:  go(github.com/go-ole/go-ole)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/joho/godotenv)
BuildRequires:  go(github.com/jzelinskie/whirlpool)
BuildRequires:  go(github.com/klauspost/cpuid/v2)
BuildRequires:  go(github.com/lufia/plan9stats)
BuildRequires:  go(github.com/mattn/go-colorable)
BuildRequires:  go(github.com/mattn/go-isatty)
BuildRequires:  go(github.com/munnerz/goautoneg)
BuildRequires:  go(github.com/power-devops/perfstat)
BuildRequires:  go(github.com/prometheus/client_golang)
BuildRequires:  go(github.com/prometheus/client_model)
BuildRequires:  go(github.com/prometheus/common)
BuildRequires:  go(github.com/prometheus/procfs)
BuildRequires:  go(github.com/shirou/gopsutil/v4)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/tklauser/go-sysconf)
BuildRequires:  go(github.com/tklauser/numcpus)
BuildRequires:  go(github.com/youmark/pkcs8)
BuildRequires:  go(github.com/yusufpapurcu/wmi)
BuildRequires:  go(github.com/zeebo/blake3)
BuildRequires:  go(github.com/zeebo/xxh3)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sync/errgroup)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(golang.org/x/time)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(gopkg.in/yaml.v3)
BuildRequires:  go(moul.io/http2curl/v2)

Provides:       go(%{go_import_path}) = %{version}

%description
This SDK provides access to Filen cloud storage, including authentication,
file operations, and client-side encryption.

%prep -a
mkdir -p %{_builddir}/rclone-test-source
tar -xf %{SOURCE1} -C %{_builddir}/rclone-test-source --strip-components=1

%check -p
mkdir -p %{_builddir}/go/src/github.com/rclone
ln -s %{_builddir}/rclone-test-source %{_builddir}/go/src/github.com/rclone/rclone

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
