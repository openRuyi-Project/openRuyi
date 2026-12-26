# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-shared-texture
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Host and Client shared-texture Cordis services (ctx.sharedTexture) and renderer bridge types
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:f175b66cb34ffe6269e68d979c14709fd04b31cdc8dcb559ed9780bb73e4f0db
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-shared-texture/-/dsh-shared-texture-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-shared-texture) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Host and Client shared-texture Cordis services (ctx.sharedTexture) and renderer bridge types

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-shared-texture/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-shared-texture/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-shared-texture

%changelog
%autochangelog
