# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-anthropic-ai-sdk
Version:        0.129.0
Release:        %autorelease
Summary:        The official TypeScript library for the Anthropic API
License:        MIT
URL:            github:anthropics/anthropic-sdk-typescript
VCS:            git:github:anthropics/anthropic-sdk-typescript.git
#!RemoteAsset:  sha256:52ea59b625c4d3b41c959f20a1ead4d20ca38624850ac406ccc676817c56c878
Source0:        https://registry.npmjs.org/@anthropic-ai/sdk/-/sdk-0.129.0.tgz
Provides:       npm(@anthropic-ai/sdk) = 0.129.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(standardwebhooks) = 1.4.2
BuildRequires:  npm(json-schema-to-ts) = 3.1.1
Requires:       npm(standardwebhooks) = 1.4.2
Requires:       npm(json-schema-to-ts) = 3.1.1

%description
The official TypeScript library for the Anthropic API

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@anthropic-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@anthropic-ai/sdk/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@anthropic-ai/sdk/package.json

%files
%{_prefix}/lib/node_modules/@anthropic-ai/sdk

%changelog
%autochangelog
