# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-send
Version:        1.2.1
Release:        %autorelease
Summary:        Better streaming static file server with Range and conditional-GET support
License:        MIT
URL:            pillarjs/send
VCS:            git:pillarjs/send.git
#!RemoteAsset:  sha256:3c4f95b8c3edc8990cceabee64e0f2783af660e17ab3cc3a4dd58c53c16864dc
Source0:        https://registry.npmjs.org/send/-/send-1.2.1.tgz
Provides:       npm(send) = 1.2.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(debug) = 4.4.3
BuildRequires:  npm(encodeurl) = 2.0.3
BuildRequires:  npm(escape-html) = 1.0.3
BuildRequires:  npm(etag) = 1.8.1
BuildRequires:  npm(fresh) = 2.0.0
BuildRequires:  npm(http-errors) = 2.0.1
BuildRequires:  npm(mime-types) = 3.0.2
BuildRequires:  npm(ms) = 2.1.3
BuildRequires:  npm(on-finished) = 2.4.2
BuildRequires:  npm(range-parser) = 1.3.0
BuildRequires:  npm(statuses) = 2.0.2
Requires:       npm(debug) = 4.4.3
Requires:       npm(encodeurl) = 2.0.3
Requires:       npm(escape-html) = 1.0.3
Requires:       npm(etag) = 1.8.1
Requires:       npm(fresh) = 2.0.0
Requires:       npm(http-errors) = 2.0.1
Requires:       npm(mime-types) = 3.0.2
Requires:       npm(ms) = 2.1.3
Requires:       npm(on-finished) = 2.4.2
Requires:       npm(range-parser) = 1.3.0
Requires:       npm(statuses) = 2.0.2

%description
Better streaming static file server with Range and conditional-GET support

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/send/
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/send/node_modules
ln -s %{_prefix}/lib/node_modules/debug-4.4.3 %{buildroot}%{_prefix}/lib/node_modules/send/node_modules/debug
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/send/node_modules
ln -s %{_prefix}/lib/node_modules/ms-2.1.3 %{buildroot}%{_prefix}/lib/node_modules/send/node_modules/ms

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/send/package.json

%files
%{_prefix}/lib/node_modules/send

%changelog
%autochangelog
