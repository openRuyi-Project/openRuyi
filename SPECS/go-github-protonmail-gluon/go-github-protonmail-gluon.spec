# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gluon
%define go_import_path  github.com/ProtonMail/gluon
%define commit_id       308be39be96ea49eba9926e63f0083d13384d0a8

Name:           go-github-protonmail-gluon
Version:        0+git20261212.308be39
Release:        %autorelease
Summary:        IMAP server library for Go
License:        MIT
URL:            https://github.com/ProtonMail/gluon
#!RemoteAsset:  sha256:6014d2bd3f6083d9f8c2ff985889bda9bc3f84958191222b0014abee2242904a
Source0:        https://github.com/ProtonMail/gluon/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# tests: send the charset search command as literal text
Patch2000:      2000-send-literal-search-command.patch
# Ignore stale creation events after local mailbox deletion.
Patch2001:      2001-ignore-stale-creation-after-local-mailbox-deletion.patch
# Check UID validity without counting obsolete connector events.
Patch2002:      2002-check-uid-validity-without-event-count-assumptions.patch
# Ignore stale message links to locally deleted mailboxes.
Patch2003:      2003-ignore-stale-message-links-to-deleted-mailboxes.patch
# Synchronize the UID limit test setup with connector updates.
Patch2004:      2004-synchronize-uid-limit-test-setup.patch
# Verify asynchronous seen flag updates at the next command boundary.
Patch2005:      2005-drain-asynchronous-message-flag-updates.patch
# Deliver acknowledged deletions before sending the tagged NOOP response.
Patch2006:      2006-process-pending-updates-before-noop.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/ProtonMail/go-mbox)
BuildRequires:  go(github.com/bradenaw/juniper)
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/emersion/go-imap)
BuildRequires:  go(github.com/emersion/go-imap-uidplus)
BuildRequires:  go(github.com/emersion/go-sasl)
BuildRequires:  go(github.com/felixge/fgprof)
BuildRequires:  go(github.com/golang/mock)
BuildRequires:  go(github.com/google/pprof)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/kr/pretty)
BuildRequires:  go(github.com/mattn/go-sqlite3)
BuildRequires:  go(github.com/pierrec/lz4/v4)
BuildRequires:  go(github.com/pkg/profile)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(go.uber.org/goleak)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/exp/maps)
BuildRequires:  go(golang.org/x/exp/slices)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(gopkg.in/check.v1)
BuildRequires:  go(gopkg.in/yaml.v3)

%description
Gluon provides an IMAP server implementation with persistent mailbox
state, message handling, and concurrent client support.

%files
%doc README.md
%license COPYING_NOTES.md LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
