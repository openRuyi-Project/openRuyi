# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           arrow
%define go_import_path  github.com/apache/arrow/go/v15

Name:           go-github-apache-arrow-go-v15
Version:        15.0.2
Release:        %autorelease
Summary:        Apache Arrow 15 columnar data libraries for Go
License:        Apache-2.0 AND (Apache-2.0 WITH LLVM-exception)
URL:            https://github.com/apache/arrow
#!RemoteAsset:  sha256:4735b349845bff1fe95ed11abbfed204eb092cabc37523aa13a80cb830fe5b5e
Source0:        https://github.com/apache/arrow/archive/apache-arrow-15.0.2.tar.gz#/%{_name}-%{version}.tar.gz
#!RemoteAsset:  sha256:bcd2a886bd55d1f0ec9ae7c0353ebf15c6952a376b69800bc925a7ac830887f3
Source1:        https://github.com/apache/arrow-testing/archive/ad82a736c170e97b7c8c035ebd8a801c17eec170.tar.gz#/arrow-testing-ad82a736c170e97b7c8c035ebd8a801c17eec170.tar.gz
#!RemoteAsset:  sha256:6e29b4d57f14480bc49ef11982204f85ac4aa4a75bb7e55c373229fa5e810497
Source2:        https://github.com/apache/parquet-testing/archive/d69d979223e883faef9dc6fe3cf573087243c28a.tar.gz#/parquet-testing-d69d979223e883faef9dc6fe3cf573087243c28a.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Use value format verbs for numeric array diagnostics.
Patch2000:      2000-correct-test-format-verbs.patch
# Check missing tables at statement preparation time.
Patch2001:      2001-check-missing-table-at-prepare-time.patch
# Initialize portable kernels on unsupported SIMD architectures.
Patch2002:      2002-initialize-portable-numeric-kernels.patch
# Compare infinite values before calculating ULP distance.
Patch2003:      2003-compare-nonfinite-decimals-without-nan-conversion.patch

BuildOption(check):  -timeout=20m

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  tzdata
BuildRequires:  go(github.com/go-viper/mapstructure/v2)
BuildRequires:  go(github.com/JohnCGriffin/overflow)
BuildRequires:  go(github.com/alecthomas/participle/v2)
BuildRequires:  go(github.com/andybalholm/brotli)
BuildRequires:  go(github.com/apache/thrift)
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/docopt/docopt-go)
BuildRequires:  go(github.com/dustin/go-humanize)
BuildRequires:  go(github.com/fatih/color)
BuildRequires:  go(github.com/goccy/go-json)
BuildRequires:  go(github.com/goccy/go-yaml)
BuildRequires:  go(github.com/golang/protobuf)
BuildRequires:  go(github.com/golang/snappy)
BuildRequires:  go(github.com/google/flatbuffers)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/hamba/avro/v2)
BuildRequires:  go(github.com/json-iterator/go)
BuildRequires:  go(github.com/kballard/go-shellquote)
BuildRequires:  go(github.com/klauspost/asmfmt)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/klauspost/cpuid/v2)
BuildRequires:  go(github.com/kr/text)
BuildRequires:  go(github.com/mattn/go-colorable)
BuildRequires:  go(github.com/mattn/go-isatty)
BuildRequires:  go(github.com/minio/asm2plan9s)
BuildRequires:  go(github.com/minio/c2goasm)
BuildRequires:  go(github.com/mitchellh/mapstructure)
BuildRequires:  go(github.com/modern-go/concurrent)
BuildRequires:  go(github.com/modern-go/reflect2)
BuildRequires:  go(github.com/pierrec/lz4/v4)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/remyoudompheng/bigfft)
BuildRequires:  go(github.com/rogpeppe/go-internal)
BuildRequires:  go(github.com/stretchr/objx)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/mock)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(github.com/stretchr/testify/suite)
BuildRequires:  go(github.com/substrait-io/substrait-go)
BuildRequires:  go(github.com/tidwall/gjson)
BuildRequires:  go(github.com/tidwall/match)
BuildRequires:  go(github.com/tidwall/pretty)
BuildRequires:  go(github.com/tidwall/sjson)
BuildRequires:  go(github.com/zeebo/xxh3)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/exp/maps)
BuildRequires:  go(golang.org/x/exp/slices)
BuildRequires:  go(golang.org/x/mod)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sync/errgroup)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(golang.org/x/tools)
BuildRequires:  go(golang.org/x/xerrors)
BuildRequires:  go(gonum.org/v1/gonum)
BuildRequires:  go(google.golang.org/genproto/googleapis/rpc)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/grpc/codes)
BuildRequires:  go(google.golang.org/grpc/credentials)
BuildRequires:  go(google.golang.org/grpc/metadata)
BuildRequires:  go(google.golang.org/grpc/status)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/reflect/protoreflect)
BuildRequires:  go(google.golang.org/protobuf/runtime/protoimpl)
BuildRequires:  go(google.golang.org/protobuf/types)
BuildRequires:  go(gopkg.in/yaml.v3)
BuildRequires:  go(modernc.org/libc)
BuildRequires:  go(modernc.org/mathutil)
BuildRequires:  go(modernc.org/memory)
BuildRequires:  go(modernc.org/sqlite)

Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/JohnCGriffin/overflow)
Requires:       go(github.com/andybalholm/brotli)
Requires:       go(github.com/apache/thrift)
Requires:       go(github.com/goccy/go-json)
Requires:       go(github.com/golang/snappy)
Requires:       go(github.com/google/flatbuffers)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/hamba/avro/v2)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/pierrec/lz4/v4)
Requires:       go(github.com/stretchr/testify/mock)
Requires:       go(github.com/substrait-io/substrait-go)
Requires:       go(github.com/tidwall/sjson)
Requires:       go(github.com/zeebo/xxh3)
Requires:       go(golang.org/x/exp)
Requires:       go(golang.org/x/exp/maps)
Requires:       go(golang.org/x/exp/slices)
Requires:       go(golang.org/x/sync/errgroup)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/xerrors)
Requires:       go(gonum.org/v1/gonum)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/grpc/codes)
Requires:       go(google.golang.org/grpc/credentials)
Requires:       go(google.golang.org/grpc/metadata)
Requires:       go(google.golang.org/grpc/status)
Requires:       go(google.golang.org/protobuf/proto)
Requires:       go(google.golang.org/protobuf/reflect/protoreflect)
Requires:       go(google.golang.org/protobuf/runtime/protoimpl)
Requires:       go(google.golang.org/protobuf/types)
Requires:       go(modernc.org/sqlite)

%description
Apache Arrow provides columnar arrays, vectorized operations, IPC, Flight,
and Parquet libraries. This package preserves the version 15 Go API.

%prep -a
# Package the complete go module from this monorepo archive.
cp NOTICE.txt go/
find . -maxdepth 1 -mindepth 1 -not -name go -exec rm -rf {} +
shopt -s dotglob
mv go/* .
rmdir go
# Restore the exact upstream test-data submodule revisions.
mkdir -p arrow-testing
tar -xf %{SOURCE1} -C arrow-testing --strip-components=1
mkdir -p parquet-testing
tar -xf %{SOURCE2} -C parquet-testing --strip-components=1
# Parquet inspection commands are development tools, not public library APIs.
rm -rf parquet/cmd

%check -p
export ARROW_TEST_DATA="%{_builddir}/go/src/%{go_import_path}/arrow-testing/data"
export PARQUET_TEST_DATA="%{_builddir}/go/src/%{go_import_path}/parquet-testing/data"

%install -a
# Keep fixtures through checks and omit auxiliary data repositories from the RPM.
rm -rf %{buildroot}%{go_sys_gopath}/%{go_import_path}/arrow-testing
rm -rf %{buildroot}%{go_sys_gopath}/%{go_import_path}/parquet-testing

%files
%doc README.md
%license LICENSE.txt NOTICE.txt
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
