# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           arrow-go
%define go_import_path  github.com/apache/arrow-go/v18
# avro, exprs and parquet_reader import modules that are not packaged: hamba/avro,
# substrait-go and pterm. parquet_schema needs a newer docopt-go than its last
# release.
%define go_test_exclude_glob %{shrink:
    %{go_import_path}/arrow/avro*
    %{go_import_path}/arrow/compute/exprs*
    %{go_import_path}/parquet/cmd/parquet_reader
    %{go_import_path}/parquet/cmd/parquet_schema
}
# These tests read the arrow-testing and parquet-testing Git submodules, which are
# not in the source archive.
%define go_test_flags_default -v -skip '^(Example_reader|TestArrowReaderAdHocReadDecimals|TestArrowReaderAdHocReadFloat16s|TestArrowReaderCanceledContext|TestBadReader|TestByteStreamSplitEncodingFileRead|TestCustomTypeConversion|TestDeltaByteArray|TestFileEncryptionDecryption|TestLZ4RawFileRead|TestLZ4RawLargerFileRead|TestListColumns|TestParquetTestingCSVWriter|TestRleBooleanEncodingFileRead)$'

Name:           go-github-apache-arrow-go-v18
Version:        18.5.0
Release:        %autorelease
Summary:        Official Go implementation of Apache Arrow
License:        Apache-2.0
URL:            https://github.com/apache/arrow-go
#!RemoteAsset:  sha256:b275233fd8e94ef464da40e82ea8de61df929c14dddb5b5fd884925e9677f1ed
Source0:        https://github.com/apache/arrow-go/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# https://github.com/apache/arrow-go/pull/627
Patch1000:      1000-Fix-prepared-statement-test-with-newer-sqlite.patch
# https://github.com/apache/arrow-go/pull/687
Patch1001:      1001-Fix-crash-when-a-closed-session-is-reused.patch
Patch2000:      2000-Fix-nil-math-functions-on-riscv64.patch

BuildOption(prep):  -n %{_name}-%{version}
# Newer go vet rejects some format strings in the tests.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/andybalholm/brotli)
BuildRequires:  go(github.com/apache/thrift)
BuildRequires:  go(github.com/cespare/xxhash/v2)
BuildRequires:  go(github.com/goccy/go-json)
BuildRequires:  go(github.com/golang/snappy)
BuildRequires:  go(github.com/google/flatbuffers)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/klauspost/cpuid/v2)
BuildRequires:  go(github.com/pierrec/lz4/v4)
BuildRequires:  go(github.com/stoewer/go-strcase)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/zeebo/xxh3)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/xerrors)
BuildRequires:  go(gonum.org/v1/gonum)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(modernc.org/sqlite)
BuildRequires:  tzdata

Requires:       go(github.com/andybalholm/brotli)
Requires:       go(github.com/apache/thrift)
Requires:       go(github.com/cespare/xxhash/v2)
Requires:       go(github.com/goccy/go-json)
Requires:       go(github.com/golang/snappy)
Requires:       go(github.com/google/flatbuffers)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/pierrec/lz4/v4)
Requires:       go(github.com/stoewer/go-strcase)
Requires:       go(github.com/stretchr/testify)
Requires:       go(github.com/zeebo/xxh3)
Requires:       go(golang.org/x/exp)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/xerrors)
Requires:       go(gonum.org/v1/gonum)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/protobuf)
Requires:       go(modernc.org/sqlite)

%description
Apache Arrow (https://arrow.apache.org) is a cross-language development
platform for in-memory data. It specifies a standardized language-
independent columnar memory format for flat and hierarchical data,
organized for efficient analytic operations on modern hardware. It also
provides computational libraries and zero-copy streaming messaging and
inter-process communication.

%files
%license LICENSE*
%doc README*
%{go_sys_gopath}/%{go_import_path}
%exclude %{go_sys_gopath}/%{go_import_path}/arrow/avro
%exclude %{go_sys_gopath}/%{go_import_path}/arrow/compute/exprs

%changelog
%autochangelog
