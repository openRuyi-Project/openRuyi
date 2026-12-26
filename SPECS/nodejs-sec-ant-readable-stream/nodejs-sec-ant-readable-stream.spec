# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-sec-ant-readable-stream
Version:        0.4.1
Release:        %autorelease
Summary:        A tiny, zero-dependency yet spec-compliant asynchronous iterator polyfill/ponyfill for ReadableStreams.
License:        MIT
URL:            https://github.com/Sec-ant/readable-stream
VCS:            git:https://github.com/Sec-ant/readable-stream.git
#!RemoteAsset:  sha256:246162871a4c2e31572dc4a9dc5777b2e45474d815c0dbca3e6e25180f553b75
Source0:        https://registry.npmjs.org/@sec-ant/readable-stream/-/readable-stream-0.4.1.tgz
Provides:       npm(@sec-ant/readable-stream) = 0.4.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A tiny, zero-dependency yet spec-compliant asynchronous iterator polyfill/ponyfill for ReadableStreams.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@sec-ant
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@sec-ant/readable-stream/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@sec-ant/readable-stream/package.json

%files
%{_prefix}/lib/node_modules/@sec-ant/readable-stream

%changelog
%autochangelog
