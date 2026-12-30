# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           sarama
%define go_import_path  github.com/IBM/sarama

Name:           go-github-ibm-sarama
Version:        1.62.0
Release:        %autorelease
Summary:        Go client for Apache Kafka
License:        MIT
URL:            https://github.com/IBM/sarama
#!RemoteAsset:  sha256:7929070bdde1592230dfdc6af82fd2ab3c1115ef63f54eb8d71e26645ffbbed0
Source0:        https://github.com/IBM/sarama/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/eapache/go-resiliency)
BuildRequires:  go(github.com/jcmturner/gofork)
BuildRequires:  go(github.com/jcmturner/gokrb5/v8)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/pierrec/lz4/v4)
BuildRequires:  go(github.com/rcrowley/go-metrics)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(go.uber.org/goleak)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sys)

Requires:       go(github.com/davecgh/go-spew)
Requires:       go(github.com/eapache/go-resiliency)
Requires:       go(github.com/jcmturner/gofork)
Requires:       go(github.com/jcmturner/gokrb5/v8)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/pierrec/lz4/v4)
Requires:       go(github.com/rcrowley/go-metrics)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/sys)

%description
Sarama is a pure-Go client for Apache Kafka 0.8 and later. MinIO uses
it as a Kafka event-notification target.

%prep -a
# examples/ are sample programs with nested modules, not the library.
rm -rf examples
# MinIO imports tools/tls. Keep that helper and omit the diagnostic programs.
find tools -mindepth 1 -maxdepth 1 ! -name tls -exec rm -rf {} +

%files
%doc CHANGELOG.md README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
