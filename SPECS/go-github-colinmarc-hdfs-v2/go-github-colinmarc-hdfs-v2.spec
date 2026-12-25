# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           hdfs
%define go_import_path  github.com/colinmarc/hdfs/v2

Name:           go-github-colinmarc-hdfs-v2
Version:        2.4.0
Release:        %autorelease
Summary:        Native Hadoop filesystem client for Go
License:        MIT
URL:            https://github.com/colinmarc/hdfs
#!RemoteAsset:  sha256:e2785f5c0fcab0ad1ec02396e38b265c216c1e4096049347f039a16be5b7b82d
Source0:        https://github.com/colinmarc/hdfs/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules
# These integration tests require a configured Hadoop NameNode and DataNodes.
# Offline configuration, RPC, SASL, and transfer tests remain enabled.
BuildOption(check):  -skip '^(TestNewWithMultipleNodes|TestReadFile|TestCopyToLocal|TestCopyToRemote|TestContentSummaryDir|TestContentSummaryFile|TestContentSummaryNonExistent|TestContentSummaryDirWithoutPermission|TestServerDefaults|TestFileRead|TestReadEmptyFile|TestFileBigRead|TestFileBigReadWeirdSizes|TestFileBigReadWeirdSizesMisalignment|TestFileBigReadN|TestFileReadNil|TestFileReadAt|TestFileReadAtEOF|TestFileReadOversizedBuffer|TestFileSeek|TestFileSeekReadSkip|TestFileReadDir|TestFileReadDirnames|TestFileReadDirMany|TestOpenFileWithoutPermission|TestFileChecksum|TestFileReadDeadline|TestFileReadDeadlineBefore|TestFileChecksumDeadline|TestFileChecksumDeadlineBefore|TestFileWrite|TestFileBigWrite|TestFileBigWriteMultipleBlocks|TestFileBigWriteWeirdBlockSize|TestFileBigWriteReplication|TestFileWriteSmallFlushes|TestCreateEmptyFile|TestCreateFileAlreadyExistsException|TestCreateFileAlreadyBeingCreatedException|TestCreateEmptyFileWithoutParent|TestCreateEmptyFileWithoutPermission|TestFileAppend|TestFileAppendEmptyFile|TestFileAppendLastBlockFull|TestFileAppendRepeatedly|TestFileWriteDeadline|TestFileWriteDeadlineBefore|TestFileAppendDeadline|TestFileAppendDeadlineBefore|TestMkdir|TestMkdirExists|TestMkdirWithoutParent|TestMkdirAll|TestMkdirAllExists|TestMkdirWIthoutPermission|TestMkdirAllWIthoutPermission|TestChmod|TestChmodDir|TestChmodNonexistent|TestChmodWithoutPermission|TestChown|TestChownDir|TestChownNonexistent|TestChownWithoutPermission|TestChtimes|TestReadDir|TestReadDirTrailingSlash|TestReadEmptyDir|TestReadDirNonexistent|TestReadDirWithoutPermission|TestRemoveFile|TestRemoveEmptyDir|TestRemoveNonEmptyDir|TestRemoveNonexistent|TestRemoveWithoutPermission|TestRemoveAllEmptyDir|TestRemoveAllNonEmptyDir|TestRemoveAllNonexistent|TestRemoveAllWithoutPermission|TestRename|TestRenameSrcNotExistent|TestRenameDestExists|TestRenameWithoutPermissionForSrc|TestRenameWithoutPermissionForDest|TestAllowSnapshot|TestDisallowSnapshot|TestSnapshot|TestDeleteSnapshot|TestStatFs|TestStat|TestStatEmptyFile|TestStatNotExistent|TestStatDir|TestStatDirWithoutPermission|TestTruncate|TestTruncateToZero|TestTruncateSizeTooBig|TestTruncateSizeNegative|TestTruncateNoExist|TestTruncateDir|TestTruncateWithoutPermission|TestWalk|TestWalkError|TestListXAttrs|TestListXAttrsNonexistent|TestListXAttrsEmpty|TestListXAttrsDir|TestGetXAttrs|TestGetXAttrsNonexistent|TestGetXAttrsEmpty|TestGetXAttrsNoKeys|TestGetXAttrsNonexistentKeys|TestGetXAttrsWithoutPermission|TestGetXAttrsTrusted|TestSetXAttrNonexistent|TestSetXAttrWithoutPermission|TestSetXAttrsTrusted|TestRemoveXAttrs|TestRemoveXAttrsNonexistent|TestRemoveXAttrsEmpty|TestRemoveXAttrsNoMatchingKey|TestRemoveXAttrsWithoutPermission|TestRemoveXAttrsTrusted)$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/hashicorp/go-uuid)
BuildRequires:  go(github.com/jcmturner/aescts/v2)
BuildRequires:  go(github.com/jcmturner/dnsutils/v2)
BuildRequires:  go(github.com/jcmturner/gofork)
BuildRequires:  go(github.com/jcmturner/goidentity/v6)
BuildRequires:  go(github.com/jcmturner/gokrb5/v8)
BuildRequires:  go(github.com/jcmturner/rpc/v2)
BuildRequires:  go(github.com/pborman/getopt)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/reflect/protoreflect)
BuildRequires:  go(google.golang.org/protobuf/runtime/protoimpl)
BuildRequires:  go(gopkg.in/yaml.v3)

Provides:       go(%{go_import_path}) = %{version}

%description
This library accesses HDFS directly through the Hadoop protocol buffers
API and exposes file operations modeled on Go's standard os package.

%files
%doc README.md
%license LICENSE.txt
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
