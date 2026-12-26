# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-experimental-liveshare-protocol
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Liveshare wire frames and the identity contract shared by the owner bundle and the Relay
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:fe3c8468f7bdbbd0bba4b1ead39c92d6b3ab3d72e0a4121388540d4c7f475c93
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-experimental-liveshare-protocol/-/dsh-experimental-liveshare-protocol-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-experimental-liveshare-protocol) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Liveshare wire frames and the identity contract shared by the owner bundle and the Relay

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-liveshare-protocol/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-liveshare-protocol/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-liveshare-protocol

%changelog
%autochangelog
