# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-google-genai
Version:        3.6.1
Release:        %autorelease
Summary:        @google/genai
License:        Apache-2.0
URL:            https://github.com/googleapis/js-genai
VCS:            git:https://github.com/googleapis/js-genai.git
#!RemoteAsset:  sha256:1a2b55b32a85991f3396d86f226fee82c8bad9b803889dc27803f2e75cedc8a8
Source0:        https://registry.npmjs.org/@google/genai/-/genai-3.6.1.tgz
Provides:       npm(@google/genai) = 3.6.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(google-auth-library) = 10.9.1
BuildRequires:  npm(p-retry) = 4.6.2
BuildRequires:  npm(protobufjs) = 7.6.6
BuildRequires:  npm(ws) = 8.21.3
Requires:       npm(google-auth-library) = 10.9.1
Requires:       npm(p-retry) = 4.6.2
Requires:       npm(protobufjs) = 7.6.6
Requires:       npm(ws) = 8.21.3

%description
@google/genai

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@google
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@google/genai/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@google/genai/package.json

%files
%{_prefix}/lib/node_modules/@google/genai

%changelog
%autochangelog
