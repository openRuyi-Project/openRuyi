# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           arrow-go
%define go_import_path  github.com/apache/arrow-go/v18

Name:           go-github-apache-arrow-go-v18
Version:        18.7.0
Release:        %autorelease
Summary:        Apache Arrow columnar data libraries for Go
License:        Apache-2.0 AND BSD-3-Clause AND (Apache-2.0 WITH LLVM-exception) AND MIT
URL:            https://github.com/apache/arrow-go
#!RemoteAsset:  sha256:1411295303cb90769b8b9d52a2080cb7357fbc80d392cfcf9c22ec1fd049db54
Source0:        https://github.com/apache/arrow-go/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
#!RemoteAsset:  sha256:11c4631fc677cb93aa6fe8e1d141685b86e4ff0c4465e3bea8aec24a0f5ecb23
Source1:        https://github.com/apache/arrow-testing/archive/6a7b02fac93d8addbcdbb213264e58bfdc3068e4.tar.gz#/arrow-testing-6a7b02fac93d8addbcdbb213264e58bfdc3068e4.tar.gz
#!RemoteAsset:  sha256:bca8321aa0fdbd3cab5285307d47aaf286bd3245f2d2f4a755bdf5b4c249cc39
Source2:        https://github.com/apache/parquet-testing/archive/92d45b0752487a4b55fb7f1581c8126ee3e73b0d.tar.gz#/parquet-testing-92d45b0752487a4b55fb7f1581c8126ee3e73b0d.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Correct test format verbs and registry Go version.
Patch2000:      2000-correct-format-verbs-and-go-build-tag.patch
# Compare infinite values before calculating ULP distance.
Patch2001:      2001-compare-nonfinite-decimals-without-nan-conversion.patch
# Initialize portable sum kernels on unsupported SIMD architectures.
Patch2002:      2002-initialize-portable-sum-kernels.patch

BuildOption(check):  -timeout=20m

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(cloud.google.com/go)
BuildRequires:  go(github.com/andybalholm/brotli)
BuildRequires:  go(github.com/antlr4-go/antlr/v4)
BuildRequires:  go(github.com/apache/thrift)
BuildRequires:  go(github.com/cespare/xxhash/v2)
BuildRequires:  go(github.com/clipperhouse/uax29/v2)
BuildRequires:  go(github.com/cockroachdb/apd/v3)
BuildRequires:  go(github.com/containerd/console)
BuildRequires:  go(github.com/creasty/defaults)
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/dustin/go-humanize)
BuildRequires:  go(github.com/go-viper/mapstructure/v2)
BuildRequires:  go(github.com/goccy/go-json)
BuildRequires:  go(github.com/goccy/go-yaml)
BuildRequires:  go(github.com/golang/snappy)
BuildRequires:  go(github.com/google/flatbuffers)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/gookit/color)
BuildRequires:  go(github.com/hamba/avro/v2)
BuildRequires:  go(github.com/json-iterator/go)
BuildRequires:  go(github.com/klauspost/asmfmt)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/klauspost/cpuid/v2)
BuildRequires:  go(github.com/kr/text)
BuildRequires:  go(github.com/mattn/go-isatty)
BuildRequires:  go(github.com/mattn/go-runewidth)
BuildRequires:  go(github.com/minio/asm2plan9s)
BuildRequires:  go(github.com/minio/c2goasm)
BuildRequires:  go(github.com/modern-go/concurrent)
BuildRequires:  go(github.com/modern-go/reflect2)
BuildRequires:  go(github.com/ncruces/go-strftime)
BuildRequires:  go(github.com/pierrec/lz4/v4)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/remyoudompheng/bigfft)
BuildRequires:  go(github.com/stoewer/go-strcase)
BuildRequires:  go(github.com/stretchr/objx)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/mock)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(github.com/stretchr/testify/suite)
BuildRequires:  go(github.com/substrait-io/substrait)
BuildRequires:  go(github.com/substrait-io/substrait-go/v8)
BuildRequires:  go(github.com/substrait-io/substrait-protobuf/go)
BuildRequires:  go(github.com/tidwall/gjson)
BuildRequires:  go(github.com/tidwall/match)
BuildRequires:  go(github.com/tidwall/pretty)
BuildRequires:  go(github.com/tidwall/sjson)
BuildRequires:  go(github.com/xo/terminfo)
BuildRequires:  go(github.com/zeebo/xxh3)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/mod)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sync/errgroup)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(golang.org/x/tools)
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
Requires:       go(github.com/andybalholm/brotli)
Requires:       go(github.com/apache/thrift)
Requires:       go(github.com/cespare/xxhash/v2)
Requires:       go(github.com/goccy/go-json)
Requires:       go(github.com/google/flatbuffers)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/hamba/avro/v2)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/pierrec/lz4/v4)
Requires:       go(github.com/stoewer/go-strcase)
Requires:       go(github.com/stretchr/testify/mock)
Requires:       go(github.com/substrait-io/substrait-go/v8)
Requires:       go(github.com/tidwall/sjson)
Requires:       go(github.com/zeebo/xxh3)
Requires:       go(golang.org/x/exp)
Requires:       go(golang.org/x/sync/errgroup)
Requires:       go(golang.org/x/sys)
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
Apache Arrow provides columnar data structures, vectorized operations,
IPC, Flight, and Parquet support for Go applications.

%prep -a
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
# Keep the data available in the build tree for checks; omit auxiliary data repositories from the RPM.
rm -rf %{buildroot}%{go_sys_gopath}/%{go_import_path}/arrow-testing
rm -rf %{buildroot}%{go_sys_gopath}/%{go_import_path}/parquet-testing

%files
%doc README.md
%license LICENSE.txt NOTICE.txt
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
