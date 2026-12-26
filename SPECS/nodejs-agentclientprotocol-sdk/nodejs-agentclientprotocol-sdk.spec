# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-agentclientprotocol-sdk
Version:        1.4.0
Release:        %autorelease
Summary:        The Agent Client Protocol (ACP) is a protocol that standardizes communication between *code editors* (interactive programs for viewing and editing source code) and *coding agents* (programs that use generative AI to autonomously modify code).
License:        Apache-2.0
URL:            https://github.com/agentclientprotocol/typescript-sdk
VCS:            git:https://github.com/agentclientprotocol/typescript-sdk.git
#!RemoteAsset:  sha256:db25c9461f701e94dbb275632ccdf570e53e62065b6b863b468a1e2b3d44e1ae
Source0:        https://registry.npmjs.org/@agentclientprotocol/sdk/-/sdk-1.4.0.tgz
Provides:       npm(@agentclientprotocol/sdk) = 1.4.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(zod) = 4.6.6
Requires:       npm(zod) = 4.6.6

%description
The Agent Client Protocol (ACP) is a protocol that standardizes communication between *code editors* (interactive programs for viewing and editing source code) and *coding agents* (programs that use generative AI to autonomously modify code).

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@agentclientprotocol
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@agentclientprotocol/sdk/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@agentclientprotocol/sdk/package.json

%files
%{_prefix}/lib/node_modules/@agentclientprotocol/sdk

%changelog
%autochangelog
