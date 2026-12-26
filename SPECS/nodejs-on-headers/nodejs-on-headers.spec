# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-on-headers
Version:        1.1.0
Release:        %autorelease
Summary:        Execute a listener when a response is about to write headers
License:        MIT
URL:            jshttp/on-headers
VCS:            git:jshttp/on-headers.git
#!RemoteAsset:  sha256:61d26f38ccb55dab8b127208f8ffa6f88d0299b673dba81022a517019b788d54
Source0:        https://registry.npmjs.org/on-headers/-/on-headers-1.1.0.tgz
Provides:       npm(on-headers) = 1.1.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Execute a listener when a response is about to write headers

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/on-headers/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/on-headers/package.json

%files
%{_prefix}/lib/node_modules/on-headers

%changelog
%autochangelog
