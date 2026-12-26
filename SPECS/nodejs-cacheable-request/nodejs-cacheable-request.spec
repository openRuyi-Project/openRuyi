# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-cacheable-request
Version:        13.0.19
Release:        %autorelease
Summary:        Wrap native HTTP requests with RFC compliant cache support
License:        MIT
URL:            https://github.com/jaredwray/cacheable
VCS:            git:https://github.com/jaredwray/cacheable.git
#!RemoteAsset:  sha256:873b2bc577becd82dd2caa14f4e646edae5f80d12e7767db59425462e1d9a328
Source0:        https://registry.npmjs.org/cacheable-request/-/cacheable-request-13.0.19.tgz
Provides:       npm(cacheable-request) = 13.0.19
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@types/http-cache-semantics) = 4.2.0
BuildRequires:  npm(get-stream) = 9.0.1
BuildRequires:  npm(http-cache-semantics) = 4.3.0
BuildRequires:  npm(keyv) = 5.6.0
BuildRequires:  npm(mimic-response) = 4.0.0
BuildRequires:  npm(normalize-url) = 8.1.1
BuildRequires:  npm(responselike) = 4.0.2
Requires:       npm(@types/http-cache-semantics) = 4.2.0
Requires:       npm(get-stream) = 9.0.1
Requires:       npm(http-cache-semantics) = 4.3.0
Requires:       npm(keyv) = 5.6.0
Requires:       npm(mimic-response) = 4.0.0
Requires:       npm(normalize-url) = 8.1.1
Requires:       npm(responselike) = 4.0.2

%description
Wrap native HTTP requests with RFC compliant cache support

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/cacheable-request/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/cacheable-request/package.json

%files
%{_prefix}/lib/node_modules/cacheable-request

%changelog
%autochangelog
